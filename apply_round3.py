"""Change round template: tag merges and "copy the broader tag" conditional actions.

Reads tmp/merge-config.installed.json and the library dump in tmp/library/dump, checks the result, writes tmp/merge-config.new.json and updates rules.txt.
Round 3 (2026-12-31) is already installed, so running this file again lists problems and writes nothing; copy it for a new round.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # python3 -I leaves the script folder out of the import path
import library_dump  # noqa: E402

project_dir = library_dump.project_dir
TAG_TYPE_CODE = 4
# (old target or None, new target, extra source names): retargeting keeps the old target as a source.
merges = [
    (None, "Roguelike", ["Roguelite"]),
    ("Comedy", "Funny", []),
    (None, "Dark Humor", ["Dark Comedy"]),
    ("Cartoon", "Cartoony", []),
    (None, "Story Rich", ["Narrative", "Narration"]),
    (None, "Spectacle fighter", ["Character Action Game"]),
    (None, "Cozy", ["Wholesome"]),
    (None, "party-game", ["party"]),
    (None, "Retro", ["nostalgia"]),
]
# (narrow tag, broad tag): a conditional action adds the broad tag to every game with the narrow one.
copy_actions = [("Turn-Based Combat", "Turn-based"), ("Military", "War"), ("Action Roguelike", "Roguelike")]
# Tag names this round adds to the unwanted list.
new_unwanted_tag_names = []

tag_name_by_id = library_dump.load_name_by_id("tags.jsonl")
game_count_by_tag = Counter()
for game_record in library_dump.load_game_records():
    game_count_by_tag.update({tag_name_by_id.get(tag_ref["$guid"]) for tag_ref in game_record.get("TagIds") or []})

config = json.load(open(project_dir / "tmp/merge-config.installed.json", encoding="utf-8-sig"))
rule_by_type_and_name = {(merge_rule["Type"], merge_rule["Name"]): merge_rule for merge_rule in config["MergeRules"]}
problems = []
for old_target, new_target, extra_source_names in merges:
    if old_target:
        if (TAG_TYPE_CODE, old_target) not in rule_by_type_and_name:
            problems.append(f"{old_target} is no rule target, so it can't be retargeted (round already applied?)")
            continue
        merge_rule = rule_by_type_and_name.pop((TAG_TYPE_CODE, old_target))
        if (TAG_TYPE_CODE, new_target) in rule_by_type_and_name:
            problems.append(f"{new_target} already a target")
        source_names = [source_object["Name"] for source_object in merge_rule["SourceObjects"] if source_object["Name"] != new_target] + [old_target] + extra_source_names
        merge_rule["Name"] = new_target
        merge_rule["SourceObjects"] = [{"Type": TAG_TYPE_CODE, "Name": source_name} for source_name in dict.fromkeys(source_names)]
        rule_by_type_and_name[(TAG_TYPE_CODE, new_target)] = merge_rule
        extra_source_names = [old_target] + extra_source_names
    else:
        merge_rule = rule_by_type_and_name.get((TAG_TYPE_CODE, new_target))
        if merge_rule is None:
            merge_rule = {"SourceObjects": [], "Type": TAG_TYPE_CODE, "Name": new_target}
            config["MergeRules"].append(merge_rule)
            rule_by_type_and_name[(TAG_TYPE_CODE, new_target)] = merge_rule
        merge_rule["SourceObjects"] += [{"Type": TAG_TYPE_CODE, "Name": source_name} for source_name in extra_source_names]
    if game_count_by_tag[new_target] < max(game_count_by_tag[source_name] for source_name in extra_source_names):
        problems.append(f"target smaller than a source: {new_target}")
    problems += [f"source unused: {source_name}" for source_name in extra_source_names if not game_count_by_tag[source_name]]

next_sort_no = max((conditional_action.get("SortNo", 0) for conditional_action in config["ConditionalActions"]), default=0) + 1
for narrow_tag, broad_tag in copy_actions:
    problems += [f"tag unused: {tag_name}" for tag_name in (narrow_tag, broad_tag) if not game_count_by_tag[tag_name]]
    config["ConditionalActions"].append({
        "Actions": [{"ActionType": 0, "DateValue": "0001-01-01T00:00:00", "IntValue": 0, "UlongValue": 0, "Type": TAG_TYPE_CODE, "Name": broad_tag}],
        "CanBeExecutedManually": True,
        "Conditions": [{"Comparator": 0, "ConditionPropertyType": 0, "Type": TAG_TYPE_CODE, "Name": narrow_tag}],
        "Enabled": True, "ExecuteOnNewBeforeMetadata": False, "FalseActions": [], "IgnoreConditionOnManual": False,
        "Name": f"{broad_tag} tag from {narrow_tag}", "SortNo": next_sort_no, "Type": 1,
    })
    next_sort_no += 1

unwanted_keys = {(unwanted_item["Type"], unwanted_item["Name"]) for unwanted_item in config["UnwantedItems"]}
for tag_name in new_unwanted_tag_names:
    if not game_count_by_tag[tag_name]:
        problems.append(f"unwanted value unused: {tag_name}")
    if (TAG_TYPE_CODE, tag_name) not in unwanted_keys:
        config["UnwantedItems"].append({"Type": TAG_TYPE_CODE, "Name": tag_name})
        unwanted_keys.add((TAG_TYPE_CODE, tag_name))

target_keys = {(merge_rule["Type"], merge_rule["Name"]) for merge_rule in config["MergeRules"]}
rule_target_by_source_key = {}
for merge_rule in config["MergeRules"]:
    for source_object in merge_rule["SourceObjects"]:
        source_key = (source_object["Type"], source_object["Name"])
        if source_object["Name"] != merge_rule["Name"] and source_key in target_keys:
            problems.append(f"chain: {source_object['Name']} -> {merge_rule['Name']}")
        if source_key in rule_target_by_source_key and rule_target_by_source_key[source_key] != merge_rule["Name"]:
            problems.append(f"source in two rules: {source_object['Name']}")
        rule_target_by_source_key[source_key] = merge_rule["Name"]
problems += [f"unwanted value in a rule: {unwanted_key}" for unwanted_key in unwanted_keys & (target_keys | set(rule_target_by_source_key))]
for conditional_action in config["ConditionalActions"]:
    for action_item in conditional_action["Conditions"] + conditional_action["Actions"]:
        item_key = (action_item["Type"], action_item["Name"])
        if item_key in unwanted_keys or rule_target_by_source_key.get(item_key, action_item["Name"]) != action_item["Name"]:
            problems.append(f"action uses a merged-away or unwanted value: {action_item['Name']} in {conditional_action['Name']}")
if problems:
    raise SystemExit("\n".join(problems))
(project_dir / "tmp/merge-config.new.json").write_text(json.dumps(config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

new_target_by_old_target = {old_target: new_target for old_target, new_target, _ in merges if old_target}
rules_lines = []
for rules_line in (project_dir / "rules.txt").read_text(encoding="utf-8").splitlines():
    line_fields = rules_line.split("|")
    if len(line_fields) == 5 and not rules_line.startswith("#") and line_fields[1] == "tag" and line_fields[2] in new_target_by_old_target:
        old_target = line_fields[2]
        line_fields[2] = new_target_by_old_target[old_target]
        line_fields[3] = ";".join(dict.fromkeys(line_fields[3].split(";") + [old_target]))
        rules_line = "|".join(line_fields)
    rules_lines.append(rules_line)
rules_lines.append("")
rules_lines.append("# Round 3, 2026-12-31: synonyms checked against the games where the tags disagree")
for old_target, new_target, extra_source_names in merges:
    if not old_target:
        rules_lines.append(f"safe|tag|{new_target}|{';'.join(extra_source_names)}|Same meaning; bigger tag wins")
(project_dir / "rules.txt").write_text("\n".join(rules_lines) + "\n", encoding="utf-8")
print("ok: rules", len(config["MergeRules"]), "| actions", len(config["ConditionalActions"]), "| unwanted", len(config["UnwantedItems"]))
