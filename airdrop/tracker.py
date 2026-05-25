"""Progress Tracker — Track airdrop task completion."""
import sqlite3
import logging
from pathlib import Path
from datetime import datetime

logger = logging.getLogger("hukkas.tracker")
DB_PATH = Path(__file__).parent.parent / "data" / "hukkas.db"


class ProgressTracker:
    """Tracks which airdrop tasks are completed per wallet."""

    def __init__(self):
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(DB_PATH))
        self._init_db()

    def _init_db(self):
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS airdrops (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                chain TEXT,
                url TEXT,
                status TEXT DEFAULT 'active',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                airdrop_id INTEGER REFERENCES airdrops(id),
                wallet_address TEXT,
                task_type TEXT,
                status TEXT DEFAULT 'pending',
                tx_hash TEXT,
                completed_at TIMESTAMP,
                notes TEXT
            );
        """)
        self.conn.commit()

    def add_airdrop(self, name, chain, url):
        cur = self.conn.execute(
            "INSERT INTO airdrops (name, chain, url) VALUES (?, ?, ?)",
            (name, chain, url)
        )
        self.conn.commit()
        return cur.lastrowid

    def mark_done(self, task_id, tx_hash=None):
        self.conn.execute(
            "UPDATE tasks SET status='done', tx_hash=?, completed_at=? WHERE id=?",
            (tx_hash, datetime.utcnow().isoformat(), task_id)
        )
        self.conn.commit()

    def get_stats(self):
        total = self.conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        done = self.conn.execute("SELECT COUNT(*) FROM tasks WHERE status='done'").fetchone()[0]
        return {"total": total, "done": done, "pending": total - done}
