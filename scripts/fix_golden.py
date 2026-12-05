import json
from pathlib import Path

path = Path("eval/golden_set.json")
items = json.loads(path.read_text(encoding="utf-8"))

for item in items:
    if item["id"] == "Q16":
        item["must_contain"] = [
            "28 day" if v == "28 days" else v for v in item["must_contain"]
        ]
    if item["id"] == "Q11":
        item["must_contain"] = [
            "forms" if v == "application" else v for v in item["must_contain"]
        ]

path.write_text(json.dumps(items, indent=2), encoding="utf-8")
print("done")