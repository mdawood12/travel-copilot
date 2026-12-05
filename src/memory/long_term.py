import sqlite3
from datetime import datetime, timezone

from src.config import SQLITE_MEMORY_PATH


def _connect():
    SQLITE_MEMORY_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(SQLITE_MEMORY_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS user_facts ("
        "session_id TEXT, fact TEXT, updated_at TEXT)"
    )
    return conn


def save_fact(session_id, fact):
    conn = _connect()
    conn.execute(
        "INSERT INTO user_facts (session_id, fact, updated_at) VALUES (?, ?, ?)",
        (session_id, fact, datetime.now(timezone.utc).isoformat()),
    )
    conn.commit()
    conn.close()

def get_facts(session_id):
    conn = _connect()
    rows = conn.execute(
        "SELECT fact FROM user_facts WHERE session_id = ? ORDER BY updated_at",
        (session_id,),
    ).fetchall()
    conn.close()
    return [row[0] for row in rows]