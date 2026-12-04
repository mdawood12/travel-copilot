import json
from pathlib import Path

from src.ingestion.chunk import chunk_document
from src.retrieval.embed import embed_texts
from src.retrieval.store import add_chunks

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
CHUNKS_DIR = ROOT / "data" / "chunks"
CHUNKS_FILE = CHUNKS_DIR / "chunks.jsonl"


def load_chunks():
    all_chunks = []
    for path in sorted(PROCESSED.glob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        pieces = chunk_document(doc)
        all_chunks.extend(pieces)
        print(doc["doc_id"], len(pieces))
    return all_chunks


def main():
    CHUNKS_DIR.mkdir(parents=True, exist_ok=True)
    chunks = load_chunks()
    with open(CHUNKS_FILE, "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")
    print("TOTAL CHUNKS:", len(chunks))
    texts = [c["text"] for c in chunks]
    embeddings = embed_texts(texts)
    count = add_chunks(chunks, embeddings)
    print("INDEXED IN CHROMA:", count)


if __name__ == "__main__":
    main()