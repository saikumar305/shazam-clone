import os
import psycopg2
from psycopg2.pool import SimpleConnectionPool
from contextlib import contextmanager

from dotenv import load_dotenv
load_dotenv()

# -------------------------------------------------------------------
# Database Configuration
# -------------------------------------------------------------------


DATABASE_URL = os.getenv("DATABASE_URL")

# -------------------------------------------------------------------
# Connection Pool
# -------------------------------------------------------------------
# Tune these based on load
POOL_MIN_CONN = 5
POOL_MAX_CONN = 20

pool = None


def _initialize_pool():
    """Initialize the connection pool lazily."""
    global pool
    if pool is None:
        if not DATABASE_URL:
            raise ValueError(
                "DATABASE_URL environment variable is not set. "
                "Please set it before using database connections."
            )
        pool = SimpleConnectionPool(
            minconn=POOL_MIN_CONN,
            maxconn=POOL_MAX_CONN,
            dsn=DATABASE_URL
        )


# -------------------------------------------------------------------
# Context-managed connection
# -------------------------------------------------------------------


@contextmanager
def get_conn():
    """
    Yields a PostgreSQL connection from the pool.
    Automatically commits on success, rolls back on error.
    """
    _initialize_pool()
    conn = pool.getconn()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        pool.putconn(conn)
