import re

URDU_WORDS = {
    "kya", "hai", "hain", "mein", "ka", "ki", "ke", "ko", "se", "par",
    "aur", "bhi", "kitni", "kitna", "kitne", "kaise", "kahan", "kab",
    "kyun", "mujhe", "mera", "meri", "chahiye", "batao", "bataein",
    "sakta", "sakti", "hoga", "hogi", "wala", "wali", "yeh", "woh",
    "nahi", "acha", "theek", "lagta", "karna", "degree",
}


def detect_language(text):
    if re.search(r"[\u0600-\u06FF]", text):
        return "ur"
    words = re.findall(r"[a-z]+", text.lower())
    urdu_hits = sum(1 for word in words if word in URDU_WORDS)
    if words and urdu_hits / len(words) >= 0.3:
        return "roman"
    return "en"