import json
from pathlib import Path

results = json.loads(Path("eval/results.json").read_text(encoding="utf-8"))

for r in results:
    if "error" in r:
        print(r["id"], "ERROR")
    elif "content_ok" in r and (
        not r["content_ok"] or not r["parity_ok"] or not r["faithful"]
    ):
        print(
            r["id"],
            "content:", r["content_ok"],
            "parity:", r["parity_ok"],
            "faithful:", r["faithful"],
            "missing:", r["missing"],
        )
        print("  ANSWER:", r["answer"][:300])
        print()
    elif "refusal_ok" in r and not r["refusal_ok"]:
        print(r["id"], "REFUSAL FAILED")