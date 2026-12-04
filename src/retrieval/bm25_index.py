import json

from rank_bm25 import BM25Okapi

from src.config import CHUNKS_DATA_DIR

_chunks = None
_bm25 = None


def _load():
    global _chunks, _bm25
    if _bm25 is None:
        path = CHUNKS_DATA_DIR / "chunks.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines()
        _chunks = [json.loads(line) for line in lines if line.strip()]
        tokenized = [c["text"].lower().split() for c in _chunks]
        _bm25 = BM25Okapi(tokenized)
    return _chunks, _bm25


def search(query, k=5):
    chunks, bm25 = _load()
    scores = bm25.get_scores(query.lower().split())
    order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    hits = []
    for i in order[:k]:
        hit = dict(chunks[i])
        hit["score"] = float(scores[i])
        hits.append(hit)
    return hits