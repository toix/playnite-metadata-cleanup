"""Counts games per genre, tag and feature from the LiteDB dumps in tmp/library/dump, and checks the library against its config.

Modes: counts <kind>, compact <kind>, groups, games <genre,genre>, where <name> …, rules (stdin lines kind|target|value1;value2), check.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # python3 -I leaves the script folder out of the import path
import library_dump  # noqa: E402

names_by_id_by_kind = {
    "genre": library_dump.load_name_by_id("genres.jsonl"),
    "tag": library_dump.load_name_by_id("tags.jsonl"),
    "feature": library_dump.load_name_by_id("features.jsonl"),
}
id_field_by_kind = {"genre": "GenreIds", "tag": "TagIds", "feature": "FeatureIds"}

games = library_dump.load_game_records()
game_counts_by_name_by_kind = {kind: Counter() for kind in names_by_id_by_kind}
value_names_by_game_by_kind = {kind: {} for kind in names_by_id_by_kind}
for game in games:
    for kind, id_field in id_field_by_kind.items():
        value_names = []
        for value_id in game.get(id_field) or []:
            value_names.append(names_by_id_by_kind[kind].get(value_id["$guid"], "?missing?"))
        value_names_by_game_by_kind[kind][(game["_id"]["$guid"], game["Name"])] = value_names
        game_counts_by_name_by_kind[kind].update(set(value_names))


def duplicate_match_key(name):
    match_key = name.lower().replace("&", "and")
    match_key = re.sub(r"\(.*?\)", "", match_key)
    match_key = re.sub(r"[^a-z0-9äöüß]", "", match_key)
    return re.sub(r"(es|s)$", "", match_key)


def run_check():
    """Prints the six checks of docs/workflow.md → Check for tmp/library (dump and config.json)."""
    config = json.load(open(library_dump.project_dir / "tmp/library/config.json", encoding="utf-8-sig"))
    value_keys_by_game = []
    game_count_by_value_key = Counter()
    for game in games:
        value_keys = set()
        for type_code, (dump_file, game_field, _) in library_dump.DUMP_FILE_FIELD_AND_LABEL_BY_TYPE_CODE.items():
            name_by_id = names_by_id_by_type_code[type_code]
            value_keys |= {(type_code, name_by_id.get(value_ref["$guid"])) for value_ref in game.get(game_field) or []}
        value_keys_by_game.append(value_keys)
        game_count_by_value_key.update(value_keys)
    label_by_type_code = {type_code: label for type_code, (_, _, label) in library_dump.DUMP_FILE_FIELD_AND_LABEL_BY_TYPE_CODE.items()}

    def describe(value_key):
        return f"{label_by_type_code[value_key[0]]} {value_key[1]!r} ({game_count_by_value_key[value_key]})"

    rule_name_keys = set()
    leftover_sources = []
    for merge_rule in config["MergeRules"]:
        rule_name_keys.add((merge_rule["Type"], merge_rule["Name"]))
        for source_object in merge_rule["SourceObjects"]:
            source_key = (source_object["Type"], source_object["Name"])
            rule_name_keys.add(source_key)
            if source_object["Name"] != merge_rule["Name"] and game_count_by_value_key[source_key]:
                leftover_sources.append(f"{describe(source_key)} -> {merge_rule['Name']}")
    print(f"1. Merge rule sources still on a game: {len(leftover_sources)}", *leftover_sources, sep="\n   ")

    leftover_unwanted = [describe((item["Type"], item["Name"])) for item in config["UnwantedItems"] if game_count_by_value_key[(item["Type"], item["Name"])]]
    print(f"2. Unwanted values still on a game: {len(leftover_unwanted)}", *leftover_unwanted, sep="\n   ")

    action_gaps = []
    for conditional_action in config["ConditionalActions"]:
        condition_keys = [(condition["Type"], condition["Name"]) for condition in conditional_action["Conditions"]]
        if conditional_action.get("Type") not in (0, 1) or any(condition.get("Comparator", 0) not in (0, 7) for condition in conditional_action["Conditions"]):
            action_gaps.append(f"{conditional_action['Name']}: not checked (only contains/equals with all or any)")
            continue
        added_keys = [(action["Type"], action["Name"]) for action in conditional_action["Actions"] if action.get("ActionType", 0) == 0]
        combine = all if conditional_action["Type"] == 0 else any
        missing_count = sum(1 for value_keys in value_keys_by_game if combine(key in value_keys for key in condition_keys) and not all(key in value_keys for key in added_keys))
        if missing_count:
            action_gaps.append(f"{conditional_action['Name']}: {missing_count} games meet the condition but lack an added value")
    print(f"3. Conditional actions not applied: {len(action_gaps)}", *action_gaps, sep="\n   ")

    known_values_path = library_dump.project_dir / "tmp/known-values.json"
    used_keys = {key for key, count in game_count_by_value_key.items() if count and key[1] is not None}
    if known_values_path.exists():
        known_keys = {tuple(key) for key in json.load(open(known_values_path, encoding="utf-8"))}
        new_values = sorted((describe(key) for key in used_keys - known_keys), key=str.lower)
        print(f"4. New values since the last check: {len(new_values)}", *new_values, sep="\n   ")
    else:
        print("4. New values since the last check: first check, baseline saved")
    known_values_path.write_text(json.dumps(sorted(used_keys), ensure_ascii=False) + "\n", encoding="utf-8")

    rule_names_by_lower_key = defaultdict(set)
    for type_code, name in rule_name_keys:
        rule_names_by_lower_key[(type_code, name.lower())].add(name)
    case_variants = [f"{describe(key)} vs rule name {sorted(rule_names_by_lower_key[(key[0], key[1].lower())])}" for key in sorted(used_keys, key=str)
                     if (key[0], key[1].lower()) in rule_names_by_lower_key and key[1] not in rule_names_by_lower_key[(key[0], key[1].lower())]]
    print(f"5. Values that differ from a rule name only in case: {len(case_variants)}", *case_variants, sep="\n   ")

    empty_games = []
    for game, value_keys in zip(games, value_keys_by_game):
        if game.get("Hidden"):
            continue
        missing_labels = [label for type_code, label in ((2, "genre"), (4, "tag"), (1, "feature")) if not any(key[0] == type_code for key in value_keys)]
        if missing_labels:
            empty_games.append(f"{game['Name']}: no {', '.join(missing_labels)}")
    print(f"6. Visible games without genre, tag or feature: {len(empty_games)}", *empty_games, sep="\n   ")


report_mode = sys.argv[1] if len(sys.argv) > 1 else "groups"
if report_mode == "counts":
    kind = sys.argv[2]
    for name in sorted(names_by_id_by_kind[kind].values(), key=lambda value: (-game_counts_by_name_by_kind[kind][value], value.lower())):
        print(f"{game_counts_by_name_by_kind[kind][name]}\t{name}")
elif report_mode == "compact":
    kind = sys.argv[2]
    print("; ".join(f"{name}={game_counts_by_name_by_kind[kind][name]}" for name in sorted(names_by_id_by_kind[kind].values(), key=str.lower)))
elif report_mode == "groups":
    for kind, names_by_id in names_by_id_by_kind.items():
        names_by_match_key = defaultdict(set)
        for name in names_by_id.values():
            names_by_match_key[duplicate_match_key(name)].add(name)
        for names in names_by_match_key.values():
            if len(names) > 1:
                print(kind, " | ".join(f"{name}={game_counts_by_name_by_kind[kind][name]}" for name in sorted(names)))
elif report_mode == "games":
    wanted_genres = set(sys.argv[2].split(","))
    for (game_id, game_name), genre_names in sorted(value_names_by_game_by_kind["genre"].items(), key=lambda item: item[0][1].lower()):
        if wanted_genres & set(genre_names):
            print(f"{game_name}\t{', '.join(genre_names)}")
elif report_mode == "where":
    for name in sys.argv[2:]:
        kinds = [kind for kind, names_by_id in names_by_id_by_kind.items() if name in names_by_id.values()]
        print(name, "->", kinds, [game_counts_by_name_by_kind[kind][name] for kind in kinds])
elif report_mode == "rules":
    # Each line of stdin: kind|target|value1;value2 → games with a value, and those of them already holding the target.
    for rule_line in sys.stdin.read().splitlines():
        if not rule_line.strip():
            continue
        kind, target_name, source_names_text = rule_line.split("|")
        source_names = [name.strip() for name in source_names_text.split(";")]
        missing_names = [name for name in source_names if name not in names_by_id_by_kind[kind].values()]
        affected_games = [game for game, names in value_names_by_game_by_kind[kind].items() if set(source_names) & set(names)]
        games_with_target = [game for game in affected_games if target_name in value_names_by_game_by_kind[kind][game]]
        source_counts_text = ", ".join(f"{name}={game_counts_by_name_by_kind[kind][name]}" for name in source_names)
        print(f"{len(affected_games)}\t{kind}\t{target_name}={game_counts_by_name_by_kind[kind][target_name]}\t{source_counts_text}\talready-target={len(games_with_target)}\t{'missing ' + str(missing_names) if missing_names else ''}")
elif report_mode == "check":
    names_by_id_by_type_code = {type_code: library_dump.load_name_by_id(dump_file) for type_code, (dump_file, _, _) in library_dump.DUMP_FILE_FIELD_AND_LABEL_BY_TYPE_CODE.items()}
    run_check()
