import json
from pathlib import Path

from src.retrieval.hybrid import hybrid_search

IDS = ["Q03", "Q07", "Q08", "Q09", "Q12", "Q13", "Q19", "Q30", "Q31", "Q34"]
items = {
    i["id"]: i
    for i in json.loads(Path("eval/golden_set.json").read_text(encoding="utf-8"))
}

for qid in IDS:
    item = items[qid]
    hits = hybrid_search(item["question"])
    docs = []
    for h in hits:
        if h["doc_id"] not in docs:
            docs.append(h["doc_id"])
    print(qid, "-", item["question"])
    print("   top docs:", docs)
    print()