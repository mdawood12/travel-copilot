import chromadb

from src.config import CHROMA_DIR

COLLECTION_NAME = "chunks"


def get_collection():
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    return client.get_or_create_collection(
        COLLECTION_NAME, metadata={"hnsw:space": "cosine"}
    )


def add_chunks(chunks, embeddings):
    collection = get_collection()
    collection.upsert(
        ids=[c["chunk_id"] for c in chunks],
        embeddings=embeddings,
        documents=[c["text"] for c in chunks],
        metadatas=[
            {
                "doc_id": c["doc_id"],
                "title": c["title"],
                "authority": c["authority"],
                "module": c["module"],
                "url": c["url"],
            }
            for c in chunks
        ],
    )
    return collection.count()

def search(query_embedding, k=5):
    collection = get_collection()
    result = collection.query(query_embeddings=[query_embedding], n_results=k)
    hits = []
    for i in range(len(result["ids"][0])):
        hits.append(
            {
                "chunk_id": result["ids"][0][i],
                "text": result["documents"][0][i],
                "metadata": result["metadatas"][0][i],
                "distance": result["distances"][0][i],
            }
        )
    return hits