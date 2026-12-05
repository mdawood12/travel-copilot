import json
import time
from pathlib import Path

from src.agents.critic import check_answer
from src.graph.workflow import run_graph
from src.llm.client import ask_llm
from src.pipeline import build_context

REFUSAL = "I don't have this information in my sources"
RESULTS_PATH = Path("eval/results.json")

JUDGE_TEMPLATE = """Sources:
{context}

Answer:
{reply}

Is every fact in the answer supported by the sources?
Reply with exactly one word: FAITHFUL or UNFAITHFUL."""


def judge_faithful(reply, hits):
    prompt = JUDGE_TEMPLATE.format(context=build_context(hits), reply=reply)
    verdict = ask_llm(prompt).strip().upper()
    return verdict.startswith("FAITHFUL")


items = json.loads(Path("eval/golden_set.json").read_text(encoding="utf-8"))

done = {}
if RESULTS_PATH.exists():
    for r in json.loads(RESULTS_PATH.read_text(encoding="utf-8")):
        if "error" not in r:
            done[r["id"]] = r

results = list(done.values())
q_pass = 0
q_total = 0
parity_pass = 0
faithful_pass = 0
r_pass = 0
r_total = 0
for r in results:
    if "content_ok" in r:
        q_total += 1
        q_pass += r["content_ok"]
        parity_pass += r["parity_ok"]
        faithful_pass += r["faithful"]
    elif "refusal_ok" in r:
        r_total += 1
        r_pass += r["refusal_ok"]

print("Pehle se ho chuke:", len(results))

for item in items:
    if item["type"] == "retrieval" or item["id"] in done:
        continue
    try:
        graph_result = run_graph(item["question"])
        reply = graph_result["draft"]
    except Exception as e:
        print(item["id"], "ERROR - run yahin rok raha hun")
        results.append({"id": item["id"], "error": str(e)})
        RESULTS_PATH.write_text(json.dumps(results, indent=2), encoding="utf-8")
        break
    if item["type"] == "answer":
        q_total += 1
        hits = graph_result["hits"]
        missing = [
            v
            for v in item["must_contain"]
            if v.lower().replace("-", " ") not in reply.lower().replace("-", " ")
        ]
        content_ok = not missing
        q_pass += content_ok
        number_issues = [
            i for i in check_answer(reply, hits) if i.startswith("Number")
        ]
        parity_ok = not number_issues
        parity_pass += parity_ok
        faith_ok = judge_faithful(reply, hits)
        faithful_pass += faith_ok
        print(
            item["id"],
            "content:", content_ok,
            "parity:", parity_ok,
            "faithful:", faith_ok,
            "missing:", missing,
        )
        results.append(
            {
                "id": item["id"],
                "content_ok": content_ok,
                "parity_ok": parity_ok,
                "faithful": faith_ok,
                "missing": missing,
                "answer": reply,
            }
        )
    else:
        r_total += 1
        refusal_ok = REFUSAL in reply
        r_pass += refusal_ok
        print(item["id"], "refusal:", refusal_ok)
        results.append({"id": item["id"], "refusal_ok": refusal_ok, "answer": reply})
    RESULTS_PATH.write_text(json.dumps(results, indent=2), encoding="utf-8")
    time.sleep(12)

print()
print("ANSWER CONTENT:", q_pass, "/", q_total)
print("NUMBER PARITY:", parity_pass, "/", q_total)
print("FAITHFULNESS:", faithful_pass, "/", q_total)
print("REFUSAL:", r_pass, "/", r_total)