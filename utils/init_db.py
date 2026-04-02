import sqlite3
import os
from pathlib import Path


def create_db_from_sql(sql_path, db_filename=None) -> bool:
    with open(sql_path, encoding='utf-8') as f:
        script = f.read()
    p = Path(sql_path)
    name = p.stem
    parent = p.parents[0]
    target_db = db_filename or f"{name}.sqlite"
    if os.path.isfile(f"{parent}/{target_db}"):
        return False
    db = sqlite3.connect(f"{parent}/{target_db}")
    cur = db.cursor()
    cur.executescript(script)
    db.commit()
    return True


def migrate_pages_readonly_column():
    db_path = "data/online_note.sqlite"
    if not os.path.isfile(db_path):
        return
    db = sqlite3.connect(db_path, timeout=30)
    try:
        cur = db.cursor()
        cols = [c[1] for c in cur.execute("PRAGMA table_info(pages)").fetchall()]
        if cols and "readonly" not in cols:
            cur.execute(
                "ALTER TABLE pages ADD COLUMN readonly INTEGER NOT NULL DEFAULT 0"
            )
            db.commit()
    finally:
        db.close()


def init_notepaper_db():
    create_db_from_sql("data/online_note.sql", db_filename="online_note.sqlite")
    create_db_from_sql("blueprints/data/share_id.sql")
    migrate_pages_readonly_column()


if __name__ == '__main__':
    create_db_from_sql("../data/online_note.sql", db_filename="online_note.sqlite")
