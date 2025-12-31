import uuid
from app.audio.canonical import canonicalize_audio
from app.audio.spectogram import create_spectrogram
from app.audio.peaks import find_peaks
from app.audio.hashes import generate_hashes
from app.db.repository import (
    insert_song,
    bulk_insert_fingerprints
)


def ingest_song(audio_path: str, title: str, artist: str):
    song_id = str(uuid.uuid4())

    audio = canonicalize_audio(audio_path)
    spectrogram = create_spectrogram(audio["audio"])
    peaks = find_peaks(spectrogram)
    hashes = generate_hashes(peaks)

    insert_song(
        song_id=song_id,
        title=title,
        artist=artist,
        duration=audio["duration"]
    )

    bulk_insert_fingerprints(song_id, hashes)

    return song_id
