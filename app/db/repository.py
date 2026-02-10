from app.db.session import get_conn


def insert_song(song_id, title, artist, duration):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO songs (id, title, artist, duration)
                VALUES (%s, %s, %s, %s)
                """,
                (song_id, title, artist, duration)
            )


def bulk_insert_fingerprints(song_id, hashes, batch_size=5000):
    with get_conn() as conn:
        with conn.cursor() as cur:
            for i in range(0, len(hashes), batch_size):
                batch = [
                    (h, song_id, t)
                    for h, t in hashes[i:i+batch_size]
                ]
                cur.executemany(
                    """
                    INSERT INTO fingerprints (hash, song_id, time_offset)
                    VALUES (%s, %s, %s)
                    """,
                    batch
                )


def fetch_fingerprints_by_hashes(hashes):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT hash, song_id, time_offset
                FROM fingerprints
                WHERE hash = ANY(%s)
                """,
                (hashes,)
            )
            return cur.fetchall()


def fetch_song_by_id(song_id):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, title, artist, duration
                FROM songs
                WHERE id = %s
                """,
                (song_id,)
            )
            return cur.fetchone()


def get_total_songs_count():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM songs")
            result = cur.fetchone()
            return result[0] if result else 0
