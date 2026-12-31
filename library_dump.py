"""Loads the LiteDB JSON dumps in tmp/library/dump: value names by ID and the game records."""
import json
from pathlib import Path

project_dir = Path(__file__).parent
dump_dir = project_dir / "tmp/library/dump"
# Metadata Utilities type code → (dump file, game field, label); only the collections the copy step dumps.
DUMP_FILE_FIELD_AND_LABEL_BY_TYPE_CODE = {
    0: ("categories.jsonl", "CategoryIds", "category"),
    1: ("features.jsonl", "FeatureIds", "feature"),
    2: ("genres.jsonl", "GenreIds", "genre"),
    4: ("tags.jsonl", "TagIds", "tag"),
    5: ("ageratings.jsonl", "AgeRatingIds", "age rating"),
}


def read_dump_records(file_name):
    with open(dump_dir / file_name, encoding="utf-8") as dump_file:
        return [json.loads(line) for line in dump_file if line.strip()]


def load_name_by_id(file_name):
    return {record["_id"]["$guid"]: record["Name"] for record in read_dump_records(file_name)}


def load_game_records():
    return read_dump_records("games.jsonl")
