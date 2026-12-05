from src.pipeline import answer

r1 = answer("What is the fee for HEC degree attestation?", "test1")
print("A1:", r1["answer"])

r2 = answer("Is the same fee charged for a transcript?", "test1")
print("A2:", r2["answer"])