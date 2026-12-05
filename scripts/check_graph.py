from src.graph.workflow import run_graph

r = run_graph("What is the fee for HEC degree attestation?", "test3")
print("LANGUAGE:", r["language"])
print("ISSUES:", r["issues"])
print("ANSWER:", r["draft"])