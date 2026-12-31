"""Matches each used tag against Steam's English and German tag names in tmp/steam."""
import json
import re
import subprocess
from pathlib import Path

project_dir = Path(__file__).parent
english_name_by_tag_id = {entry["tagid"]: entry["name"] for entry in json.loads((project_dir / "tmp/steam/tags-english.json").read_text(encoding="utf-8"))}
german_name_by_tag_id = {entry["tagid"]: entry["name"] for entry in json.loads((project_dir / "tmp/steam/tags-german.json").read_text(encoding="utf-8"))}
english_names = set(english_name_by_tag_id.values())
english_name_by_german_name = {german_name_by_tag_id[tag_id]: english_name for tag_id, english_name in english_name_by_tag_id.items() if tag_id in german_name_by_tag_id}


def loose_key(name):
    return re.sub(r"[^a-z0-9]", "", name.lower().replace("&", "and"))


english_name_by_loose_key = {loose_key(name): name for name in english_names}
count_lines = subprocess.run(["python3", "-I", str(project_dir / "analyze.py"), "counts", "tag"], capture_output=True, text=True, check=True).stdout.splitlines()
for line in count_lines:
    game_count, tag_name = line.split("\t", 1)
    if tag_name in english_names:
        continue
    if tag_name in english_name_by_german_name:
        print(f"german-name\t{game_count}\t{tag_name}\t-> {english_name_by_german_name[tag_name]}")
    elif loose_key(tag_name) in english_name_by_loose_key:
        print(f"spelling\t{game_count}\t{tag_name}\t-> {english_name_by_loose_key[loose_key(tag_name)]}")
    elif int(game_count) > 0:
        print(f"other-tag\t{game_count}\t{tag_name}")
