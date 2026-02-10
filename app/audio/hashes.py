FAN_OUT = 15
MIN_DT = 1
MAX_DT = 200


def generate_hashes(peaks):
    """
    Input: list of (time, freq)
    Output: list of (hash, time_offset)
    """
    print(
        f"   Creating combinatorial hashes (fan_out={FAN_OUT}, dt_range=[{MIN_DT}, {MAX_DT}])...")
    hashes = []

    for i in range(len(peaks)):
        t1, f1 = peaks[i]

        for j in range(1, FAN_OUT):
            if i + j >= len(peaks):
                break

            t2, f2 = peaks[i + j]
            dt = t2 - t1

            if MIN_DT <= dt <= MAX_DT:
                hash_val = f"{f1}|{f2}|{dt}"
                hashes.append((hash_val, t1))

    return hashes
