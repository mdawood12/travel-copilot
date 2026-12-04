import csv
import json
from pathlib import Path

from src.ingestion.clean import extract_text

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
REGISTER = ROOT / "data" / "source_register.csv"

FOLDERS = {"uk_": "uk", "pk_": "pakistan_law", "ca_": "canada", "hec_": "hec"}


def find_folder(doc_id):
    for prefix, name in FOLDERS.items():
        if doc_id.startswith(prefix):
            return name
    return None

def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    with open(REGISTER, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        folder = find_folder(row["doc_id"])
        path = RAW / folder / (row["doc_id"] + "." + row["format"])
        text = extract_text(path)
        doc = {
            "doc_id": row["doc_id"],
            "title": row["title"],
            "authority": row["authority"],
            "module": row["module"],
            "url": row["url"],
            "text": text,
        }
        out = PROCESSED / (row["doc_id"] + ".json")
        out.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        print(row["doc_id"], len(text))


if __name__ == "__main__":
    main()