from src.pipeline import answer

r = answer("HEC ki degree attestation ki fees kitni hai?", "test2")
print("LANGUAGE:", r["language"])
print(r["answer"])