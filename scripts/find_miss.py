import json
from pathlib import Path

from src.retrieval.hybrid import hybrid_search

items = [
    i
    for i in json.loads(Path("eval/golden_set.json").read_text(encoding="utf-8"))
    if i["type"] == "retrieval"
]

for item in items:
    docs = [h["doc_id"] for h in hybrid_search(item["question"])]
    if item["expected_doc"] not in docs:
        print("MISS:", item["id"], "-", item["question"])
        print("expected:", item["expected_doc"])
        print("got:", docs)