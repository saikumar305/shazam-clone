import librosa
import numpy as np
import hashlib
from collections import defaultdict


def generate_fingerprints(audio_path: str):
    y, sr = librosa.load(audio_path, mono=True)
    spectrogram = np.abs(librosa.stft(y))

    fingerprints = []

    for t in range(spectrogram.shape[1]):
        freq = int(np.argmax(spectrogram[:, t]))
        raw = f"{freq}-{t}".encode()
        h = int(hashlib.sha1(raw).hexdigest()[:16], 16)
        fingerprints.append((h, t))

    return fingerprints


def find_best_match(matches):
    """
    matches: [(song_id, offset_diff)]
    """
    counter = defaultdict(int)
    for song_id, _ in matches:
        counter[song_id] += 1

    if not counter:
        return None, 0.0

    best_song = max(counter, key=counter.get)
    confidence = counter[best_song] / sum(counter.values())

    return best_song, confidence
