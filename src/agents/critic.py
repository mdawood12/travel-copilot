import re

REFUSAL_TEXT = "I don't have this information in my sources"

def _numbers(text):
    found = re.findall(r"\d[\d,]*\.?\d*", text)
    return {n.replace(",", "").rstrip(".") for n in found}


def check_answer(draft, hits):
    issues = []
    if REFUSAL_TEXT in draft:
        return issues
    source_text = "\n".join(hit["text"] for hit in hits)
    source_numbers = _numbers(source_text)
    for number in _numbers(draft):
        if number not in source_numbers:
            issues.append(f"Number {number} is not in the sources")
    if not re.search(r"\[\d+\]", draft):
        issues.append("Answer has no source citation like [1]")
    return issues