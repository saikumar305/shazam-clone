import librosa
import numpy as np


def load_audio(audio_path: str):
    y, sr = librosa.load(audio_path, sr=44100, mono=True)
    return y, sr


def normalize_audio(audio: np.ndarray):
    peak = np.max(np.abs(audio))
    return audio / peak if peak > 0 else audio


def trim_silence(audio: np.ndarray, top_db: int = 30):
    trimmed, _ = librosa.effects.trim(audio, top_db=top_db)
    return trimmed


def canonicalize_audio(audio: np.ndarray):
    audio, sr = load_audio(audio)
    audio = normalize_audio(audio)
    audio = trim_silence(audio)

    return {
        "audio": audio.astype(np.float32),
        "sr": sr,
        "duration": librosa.get_duration(y=audio, sr=sr)
    }
