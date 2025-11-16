from __future__ import annotations

from pathlib import Path
import sqlite3

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DB_PATH = Path(__file__).resolve().parents[1] / "asana_clone.db"
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db() -> None:
    """Initialize the database from schema.sql if present.

    This keeps migrations simple for the assignment: we apply a static
    schema that approximates Asana's core entities.
    """

    schema_path = Path(__file__).resolve().parents[1] / "schema.sql"
    if not schema_path.exists():
        return

    # Use sqlite3 directly for simplicity; this avoids SQLAlchemy
    # metadata/migration overhead for the assignment.
    with schema_path.open("r", encoding="utf-8") as f:
        script = f.read()

    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(script)
        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":  # pragma: no cover
    init_db()

