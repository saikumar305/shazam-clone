from collections import defaultdict
from app.audio.canonical import canonicalize_audio
from app.audio.spectogram import create_spectrogram
from app.audio.peaks import find_peaks
from app.audio.hashes import generate_hashes
from app.audio.matching import match
from app.db.repository import fetch_fingerprints_by_hashes, fetch_song_by_id

MIN_SCORE = 30


def identify_audio(audio_path: str):
    print(f"\n🎵 Step 1: Canonicalizing audio...")
    audio = canonicalize_audio(audio_path)
    print(
        f"   Duration: {audio['duration']:.2f}s, Sample Rate: {audio['sr']} Hz")

    print(f"\n📊 Step 2: Creating spectrogram...")
    spectrogram = create_spectrogram(audio["audio"])
    print(f"   Spectrogram shape: {spectrogram.shape}")

    print(f"\n🎯 Step 3: Finding peaks...")
    peaks = find_peaks(spectrogram)
    print(f"   Found {len(peaks)} peaks")

    print(f"\n🔐 Step 4: Generating hashes...")
    sample_hashes = generate_hashes(peaks)
    print(f"   Generated {len(sample_hashes)} hashes")

    if len(sample_hashes) < MIN_SCORE:
        print(f"   ⚠️  Not enough hashes (need at least {MIN_SCORE})")
        return None

    hashes_only = [h for h, _ in sample_hashes]

    print(f"\n🗄️  Step 5: Querying database...")
    db_rows = fetch_fingerprints_by_hashes(hashes_only)
    print(f"   Found {len(db_rows)} matching fingerprints in database")

    db_results = defaultdict(list)
    for h, song_id, db_t in db_rows:
        db_results[h].append((song_id, db_t))
    print(f"   Matched {len(db_results)} unique hashes")

    print(f"\n🎼 Step 6: Matching songs...")
    match_result = match(sample_hashes, db_results)

    if not match_result or match_result["score"] < MIN_SCORE:
        print(f"   ⚠️  No strong match (score < {MIN_SCORE})")
        return None

    confidence = match_result["score"] / len(sample_hashes)
    print(f"   Match score: {match_result['score']}/{len(sample_hashes)}")
    print(f"   Confidence: {confidence*100:.1f}%")

    # Fetch song details
    print(f"\n🎵 Step 7: Fetching song details...")
    song = fetch_song_by_id(match_result["song_id"])

    if not song:
        print(f"   ⚠️  Song not found in database")
        return None

    song_id, title, artist, duration = song
    print(f"   Title: {title}")
    print(f"   Artist: {artist or 'Unknown'}")

    return {
        "song_id": str(song_id),
        "title": title,
        "artist": artist,
        "confidence": round(confidence, 3)
    }
