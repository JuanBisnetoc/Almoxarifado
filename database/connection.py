import os
import sqlite3 
from contextlib import contextmanager
_DIR_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(_DIR_BASE, "pim.db")
SCHEMA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")

def inicializar_banco(db_path=DB_FILE):
    """Cria as tabelas caso ainda não existam."""
    with open(SCHEMA_FILE, "r", encoding="utf-8") as arquivo:
        schema = arquivo.read()
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(schema)
        conn.commit()
    finally:
        conn.close()

@contextmanager
def conexao(db_path=DB_FILE):
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
