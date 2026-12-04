from src.config import TOP_K_RETRIEVAL
from src.retrieval import bm25_index, store
from src.retrieval.embed import embed_query

FETCH_K = 10


def _rrf(rankings, k=60):
    scores = {}
    by_id = {}
    for ranking in rankings:
        for rank, hit in enumerate(ranking):
            chunk_id = hit["chunk_id"]
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1.0 / (k + rank + 1)
            by_id[chunk_id] = hit
    order = sorted(scores, key=lambda cid: scores[cid], reverse=True)
    return [by_id[cid] for cid in order], scores


def hybrid_search(query, k=TOP_K_RETRIEVAL):
    vector_hits = store.search(embed_query(query), k=FETCH_K)
    vector_ranking = []
    for hit in vector_hits:
        item = dict(hit["metadata"])
        item["chunk_id"] = hit["chunk_id"]
        item["text"] = hit["text"]
        vector_ranking.append(item)
    bm25_ranking = bm25_index.search(query, k=FETCH_K)
    merged, scores = _rrf([vector_ranking, bm25_ranking])
    results = []
    for item in merged[:k]:
        item = dict(item)
        item["rrf_score"] = scores[item["chunk_id"]]
        results.append(item)
    return results