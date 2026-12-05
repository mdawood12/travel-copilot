import csv
from datetime import date

from src.config import SOURCE_REGISTER_PATH
from src.language.detect import detect_language
from src.llm.client import ask_llm
from src.memory.short_term import add_turn, get_history
from src.retrieval.hybrid import hybrid_search

LANGUAGE_NAMES = {
    "en": "English",
    "roman": "Roman Urdu (Urdu written in Latin English letters)",
    "ur": "Urdu script",
}

PROMPT_TEMPLATE = """You are a travel and immigration compliance assistant.
Answer the question using ONLY the sources below.
Rules:
- If the answer is not in the sources, say: I don't have this information in my sources.
- Copy every number, fee, date and deadline EXACTLY as written in the sources. Never change or round a number.
- After each fact, write its source number like [1] or [2].
- Keep the answer short and clear.
Write your answer in this language: {answer_language}.

Conversation so far:
{history}

Sources:
{context}

Question: {question}
"""


def build_context(hits):
    blocks = []
    for i, hit in enumerate(hits):
        blocks.append(f"[{i + 1}] {hit['title']} ({hit['url']})\n{hit['text']}")
    return "\n\n".join(blocks)


def data_as_of():
    with open(SOURCE_REGISTER_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    dates = [row["last_checked"] for row in rows if row["last_checked"]]
    return max(dates) if dates else date.today().isoformat()


def make_citations(hits):
    seen = set()
    citations = []
    for hit in hits:
        if hit["doc_id"] in seen:
            continue
        seen.add(hit["doc_id"])
        citations.append(
            {
                "doc_id": hit["doc_id"],
                "title": hit["title"],
                "url": hit["url"],
            }
        )
    return citations


def answer(text, session_id=None):
    language = detect_language(text)
    hits = hybrid_search(text)
    history = get_history(session_id) if session_id else []
    history_text = "\n".join(
        f"Q: {turn['question']}\nA: {turn['answer']}" for turn in history
    ) or "(no previous conversation)"
    prompt = PROMPT_TEMPLATE.format(
        context=build_context(hits),
        question=text,
        history=history_text,
        answer_language=LANGUAGE_NAMES[language],
    )
    reply = ask_llm(prompt)
    if session_id:
        add_turn(session_id, text, reply)
    return {
        "answer": reply,
        "citations": make_citations(hits),
        "language": language,
        "as_of": data_as_of(),
    }