-- SONG METADATA
CREATE TABLE IF NOT EXISTS songs (
    id UUID PRIMARY KEY,
    title TEXT NOT NULL,
    artist TEXT,
    duration FLOAT,
    created_at TIMESTAMP DEFAULT now()
);

-- AUDIO FINGERPRINTS (HOT TABLE)
CREATE TABLE IF NOT EXISTS fingerprints (
    hash TEXT NOT NULL,
    song_id UUID NOT NULL,
    time_offset INTEGER NOT NULL
);

-- INDEX FOR FAST LOOKUPS
CREATE INDEX IF NOT EXISTS idx_fingerprints_hash
ON fingerprints (hash);
