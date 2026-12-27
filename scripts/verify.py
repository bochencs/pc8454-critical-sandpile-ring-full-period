"""Direct sandpile checks on all small states and on deterministic long transients."""
from collections import Counter
from math import gcd

import numpy as np


def states(n, remaining):
    if n == 0:
        yield ()
        return
    for v in range(max(0, remaining - 3*(n-1)), min(3, remaining) + 1):
        for tail in states(n-1, remaining - v):
            yield (v,) + tail


def small_orbits(n):
    basin = {}
    for start in states(n, n):
        if start in basin:
            continue
        path = {}
        z = start
        while z not in path and z not in basin:
            path[z] = len(path)
            active = [v >= 2 for v in z]
            z = tuple(v - 2*active[i] + active[i-1] + active[(i+1) % n]
                      for i, v in enumerate(z))
        if z in basin:
            p = basin[z]
        else:
            p = len(path) - path[z]
            assert n % p == 0
        for initial in path:
            m = -sum(i*(v-1) for i, v in enumerate(initial)) % n
            assert p % (n // gcd(n, m)) == 0
            assert (p == 1) == (m == 0)
            assert (p == 2) == (2*m == n)
            basin[initial] = p
    print(n, len(basin), sorted(Counter(basin.values()).items()))


def long_orbit(n, target):
    # A macroscopic block of twos followed by zeros, with one grain moved.
    z = np.ones(n, dtype=np.int64)
    z[:n//2] = 2
    z[-(n//2):] = 0
    m = int(-np.arange(n) @ (z-1) % n)
    offset = (target-m) % n
    if offset:
        z[0] -= 1
        z[-offset] += 1
    assert z.min() >= 0 and z.max() <= 3 and z.sum() == n
    x = np.cumsum(z-1) - (z-1)
    x -= x.sum() // n
    m = int(x.sum())
    assert m == target and 0 < m < n/2
    height = np.cumsum(x)
    peak = np.argmax(n*height - np.arange(n)*m)
    window = peak + np.arange(-(n//4), n//4 + 1)
    site = window[np.argmax(height[window % n] + (window//n)*m)]
    i = np.arange(1-n, 1)
    lifted = i + site
    h = height[lifted % n] + (lifted//n)*m
    h -= h[-1]
    z = z[lifted % n]
    twice_b = int((2*h-i).min())
    assert twice_b < -6*n
    time = 0
    stop = None
    first_binary = None
    while True:
        left = np.roll(h, 1)
        left[0] -= m
        right = np.roll(h, -1)
        right[-1] += m
        assert np.array_equal(z, 1 + left + right - 2*h)
        if stop is None and (2*h-i).min() >= -6*n:
            stop = time
            b_index = (2*h-i).argmin()
            twice_b = int(2*h[b_index]-i[b_index])
            assert -6*n <= twice_b < -6*n+2 and i[b_index] < 0
            assert h[:b_index+1].max() <= -m and h.max() <= 0
            boundary = h[b_index]
            error = 0
        if stop is not None:
            t = time-stop
            if t <= 10*n:
                error = max(error, int(h[b_index] - boundary - t//2))
            if t >= 10*n:
                k, r = np.divmod(i + t + twice_b, n)
                floor_wave = k*m + np.maximum(0, (r-n+2*m)//2)
                assert np.all(h >= floor_wave) and np.all(h <= floor_wave + error)
                d = right-left
                if first_binary is None and d.min() >= 0 and d.max() <= 1:
                    first_binary = time
                    base = z.copy()
                if first_binary is not None and time > first_binary:
                    if np.array_equal(base, z):
                        assert time - first_binary == n
                        break
                    assert time - first_binary < n
        active = (z >= 2).astype(np.int64)
        assert np.array_equal(h+active, (left+right+1)//2)
        h += active
        z += np.roll(active, -1) + np.roll(active, 1) - 2*active
        time += 1
    assert 6*(error+1) < min(2*m, n-2*m)
    print(n, m, stop, i[b_index], twice_b, error, time-first_binary)


if __name__ == "__main__":
    print("N, number of states, (period, basin size)")
    for size in range(3, 11):
        small_orbits(size)
    print("N, M, T, B, 2b, e, period")
    for size, drift in [(96, 24), (125, 31), (128, 39), (159, 53), (189, 63), (240, 60), (320, 96)]:
        long_orbit(size, drift)
