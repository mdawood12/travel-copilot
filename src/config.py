from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CHUNKS_DATA_DIR = DATA_DIR / "chunks"
SOURCE_REGISTER_PATH = DATA_DIR / "source_register.csv"
CHROMA_DIR = PROJECT_ROOT / "chroma_db"
SQLITE_MEMORY_PATH = PROJECT_ROOT / "memory_db" / "users.sqlite"

CHUNK_SIZE_TOKENS = 600
CHUNK_OVERLAP_TOKENS = 100
TOP_K_RETRIEVAL = 8
MAX_CRITIC_RETRIES = 1
STALE_DATA_DAYS = 60