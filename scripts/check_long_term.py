from src.memory.long_term import get_facts, save_fact

save_fact("dawood", "Applying for a UK student visa")
save_fact("dawood", "Needs HEC attestation for his degree")
print(get_facts("dawood"))