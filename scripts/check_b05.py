import json
from pathlib import Path

from src.retrieval.hybrid import hybrid_search

items = json.loads(Path("eval/golden_set.json").read_text(encoding="utf-8"))
b05 = [i for i in items if i["id"] == "B05"][0]

print("QUESTION:", b05["question"])
print("EXPECTED:", b05["expected_doc"])

hits = hybrid_search(b05["question"], k=15)
for rank, hit in enumerate(hits, 1):
    print(rank, hit["doc_id"], hit["chunk_id"])