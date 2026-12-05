import json

from src.retrieval.hybrid import hybrid_search

with open("eval/golden_set.json", encoding="utf-8") as f:
    items = json.load(f)

passed = 0
for item in items:
    hits = hybrid_search(item["question"])
    found = any(hit["doc_id"] == item["expected_doc"] for hit in hits)
    print(item["id"], "PASS" if found else "MISS", item["expected_doc"])
    if found:
        passed += 1

print(f"TOP-5 SCORE: {passed}/{len(items)} = {passed / len(items):.0%}")