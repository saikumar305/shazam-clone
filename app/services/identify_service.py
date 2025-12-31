from collections import defaultdict
from app.audio.canonical import canonicalize_audio
from app.audio.spectogram import create_spectrogram
from app.audio.peaks import find_peaks
from app.audio.hashes import generate_hashes
from app.audio.matching import match
from app.db.repository import fetch_fingerprints_by_hashes

MIN_SCORE = 30


def identify_audio(audio_path: str):
    audio = canonicalize_audio(audio_path)
    spectrogram = create_spectrogram(audio["audio"])
    peaks = find_peaks(spectrogram)
    sample_hashes = generate_hashes(peaks)

    if len(sample_hashes) < MIN_SCORE:
        return None

    hashes_only = [h for h, _ in sample_hashes]

    db_rows = fetch_fingerprints_by_hashes(hashes_only)

    db_results = defaultdict(list)
    for h, song_id, db_t in db_rows:
        db_results[h].append((song_id, db_t))

    match_result = match(sample_hashes, db_results)

    if not match_result or match_result["score"] < MIN_SCORE:
        return None

    confidence = match_result["score"] / len(sample_hashes)

    return {
        "song_id": str(match_result["song_id"]),
        "confidence": round(confidence, 3)
    }
