from src.config import CHUNK_OVERLAP_TOKENS, CHUNK_SIZE_TOKENS


def chunk_text(text, size=CHUNK_SIZE_TOKENS, overlap=CHUNK_OVERLAP_TOKENS):
    words = text.split()
    chunks = []
    step = size - overlap
    for start in range(0, len(words), step):
        piece = words[start:start + size]
        if not piece:
            break
        chunks.append(" ".join(piece))
        if start + size >= len(words):
            break
    return chunks

def chunk_document(doc):
    pieces = chunk_text(doc["text"])
    chunks = []
    for i, piece in enumerate(pieces):
        chunks.append({
            "chunk_id": doc["doc_id"] + "_" + str(i + 1).zfill(3),
            "doc_id": doc["doc_id"],
            "title": doc["title"],
            "authority": doc["authority"],
            "module": doc["module"],
            "url": doc["url"],
            "text": piece,
        })
    return chunks