"""SQLite persistence layer."""
import json, sqlite3
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parents[1] / "data" / "recurrences.db"

class Database:
    def __init__(self, path=None):
        self.path = str(path or DEFAULT_DB)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def connect(self):
        con=sqlite3.connect(self.path)
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def initialize(self):
        schema=Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
        with self.connect() as con: con.executescript(schema)

    def add_recurrence(self, name, coefficients, initial):
        with self.connect() as con:
            cur=con.execute("INSERT INTO recurrences(name,coefficients,initial_terms) VALUES(?,?,?)",
                (name,json.dumps(coefficients),json.dumps(initial)))
            return cur.lastrowid

    def add_term(self, recurrence_id, n, value, method="matrix"):
        with self.connect() as con:
            con.execute("INSERT INTO computed_terms(recurrence_id,term_index,term_value,method) VALUES(?,?,?,?)",
                        (recurrence_id,n,str(value),method))

    def add_benchmarks(self, recurrence_id, rows):
        with self.connect() as con:
            con.executemany("INSERT INTO benchmarks(recurrence_id,algorithm,n,elapsed_seconds,modulus,result_mod) VALUES(?,?,?,?,?,?)",
                [(recurrence_id,r["algorithm"],r["n"],r["seconds"],r["modulus"],r["value_mod"]) for r in rows])

    def list_recurrences(self):
        with self.connect() as con:
            return con.execute("SELECT id,name,coefficients,initial_terms,created_at FROM recurrences ORDER BY id DESC").fetchall()

    def recent_terms(self, recurrence_id, limit=20):
        with self.connect() as con:
            return con.execute("SELECT term_index,term_value,method,created_at FROM computed_terms WHERE recurrence_id=? ORDER BY id DESC LIMIT ?",
                               (recurrence_id,limit)).fetchall()
