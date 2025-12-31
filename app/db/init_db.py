from pathlib import Path
from app.db.session import get_conn

SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def init_db():
    sql = SCHEMA_PATH.read_text()

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
