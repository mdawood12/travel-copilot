import json
from pathlib import Path

from src.retrieval.hybrid import hybrid_search

items = [
    item
    for item in json.loads(Path("eval/golden_set.json").read_text(encoding="utf-8"))
    if item["type"] == "retrieval"
]

passed = 0
misses = []
for item in items:
    hits = hybrid_search(item["question"])
    found = any(hit["doc_id"] == item["expected_doc"] for hit in hits[:5])
    if found:
        passed += 1
    else:
        misses.append(item["id"])
    print(item["id"], "PASS" if found else "MISS")

print(f"TOP-5 SCORE: {passed}/{len(items)} = {passed / len(items):.0%}")
if misses:
    print("MISSES:", misses)