import csv
from pathlib import Path

from src.ingestion.hashing import hash_file, hash_text

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
REGISTER = ROOT / "data" / "source_register.csv"

FOLDERS = {"uk_": "uk", "pk_": "pakistan_law", "ca_": "canada", "hec_": "hec"}


def test_raw_folders_exist():
    for folder in FOLDERS.values():
        assert (RAW / folder).is_dir()

def read_rows():
    with open(REGISTER, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_register_has_20_rows():
    rows = read_rows()
    assert len(rows) == 20


def test_all_register_files_exist():
    for row in read_rows():
        folder = None
        for prefix, name in FOLDERS.items():
            if row["doc_id"].startswith(prefix):
                folder = name
        path = RAW / folder / (row["doc_id"] + "." + row["format"])
        assert path.is_file(), row["doc_id"]

def test_hash_text_known_value():
    assert hash_text("hello") == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"


def test_hash_file_gives_64_chars():
    rows = read_rows()
    row = rows[0]
    folder = FOLDERS["uk_"]
    path = RAW / folder / (row["doc_id"] + "." + row["format"])
    result = hash_file(path)
    assert len(result) == 64