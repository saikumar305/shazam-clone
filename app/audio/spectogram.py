import librosa
import numpy as np

N_FFT = 4096  # FFT window size
HOP_LENGTH = 512  # Hop length for STFT


def create_spectrogram(audio: np.ndarray, sr: int = 44100):
    print(f"   Computing STFT (n_fft={N_FFT}, hop_length={HOP_LENGTH})...")
    stft = librosa.stft(audio, n_fft=N_FFT,
                        hop_length=HOP_LENGTH, window='hann')
    magnitude = np.abs(stft)

    print(f"   Converting to dB scale...")
    spectrogram = librosa.amplitude_to_db(magnitude, ref=np.max)

    return spectrogram


def validate_spectrogram(spec):
    assert spec.ndim == 2
    assert spec.shape[0] == 2049
