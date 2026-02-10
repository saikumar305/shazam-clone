from collections import Counter


def match(sample_hashes, db_results):
    """
    Match sample hashes against database results.

    Args:
        sample_hashes: List of (hash, time_offset) tuples from the sample
        db_results: Dict mapping hash -> list of (song_id, db_time_offset) tuples

    Returns:
        Dict with song_id and score, or None if no match
    """
    # Track time differences for each song
    song_time_diffs = {}

    for sample_hash, sample_time in sample_hashes:
        if sample_hash not in db_results:
            continue

        for song_id, db_time in db_results[sample_hash]:
            # Calculate time difference
            time_diff = db_time - sample_time

            if song_id not in song_time_diffs:
                song_time_diffs[song_id] = []

            song_time_diffs[song_id].append(time_diff)

    if not song_time_diffs:
        print(f"   No matching songs found in database")
        return None

    print(f"   Analyzing {len(song_time_diffs)} candidate songs...")
    # Find the song with the most consistent time differences
    best_song_id = None
    best_score = 0

    for song_id, time_diffs in song_time_diffs.items():
        # Count occurrences of each time difference
        time_diff_counter = Counter(time_diffs)
        # The score is the most common time difference count
        score = time_diff_counter.most_common(1)[0][1]

        if score > best_score:
            best_score = score
            best_song_id = song_id

    print(f"   Best match: Song ID {best_song_id} with score {best_score}")

    return {
        "song_id": best_song_id,
        "score": best_score
    }
