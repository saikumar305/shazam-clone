import numpy as np
from scipy.ndimage import maximum_filter

PEAK_NEIGHBORHOOD_SIZE = (20, 20)
MIN_DB = -30


def find_peaks(spectrogram: np.ndarray):
    print(
        f"   Applying maximum filter (neighborhood={PEAK_NEIGHBORHOOD_SIZE})...")
    local_max = maximum_filter(spectrogram, size=PEAK_NEIGHBORHOOD_SIZE)

    print(f"   Identifying peaks (min_db={MIN_DB})...")
    peaks_mask = spectrogram == local_max
    peaks_mask &= spectrogram >= MIN_DB

    peaks = np.argwhere(peaks_mask).tolist()

    return [(int(time), int(freq)) for freq, time in peaks]
