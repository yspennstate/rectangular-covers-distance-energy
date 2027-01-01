from collections import Counter
from itertools import product

print("check,cases,failures,control_failures")

scales = 0
scale_bad = 0
index_bad = 0
even = 0
odd = 0

for n in range(41):
    h0 = (n + 1) // 2
    for k in range(n + 1):
        h = (n + k + 1) // 2
        m = n - h
        M = 2 ** m
        L = 2 ** n
        count = 4 ** (h - h0)
        scales += 1
        scale_bad += int(count * M * M * (1 + n % 2) != L)
        index_bad += int(m // 2 > n // 4)
        even += int(n % 2 == 0)
        odd += int(n % 2 == 1)

print("scale_identity", scales, scale_bad, 0, sep=",")
print("index_range", scales, index_bad, 0, sep=",")
print("even_depth", even, 0, 0, sep=",")
print("odd_depth", odd, 0, 0, sep=",")

pairs = 0
curve_bad = 0
flat_bad = 0

for m in range(9):
    M = 2 ** m
    terminal = 2 ** (m // 2)
    curve = Counter()
    flat = Counter()

    for a in range(M):
        for b in range(M):
            t = 1
            while 2 * t <= terminal and 2 * t * abs(a - b) <= M:
                t *= 2
            curve[t, a + b, (a * a + b * b) // M] += 1
            flat[t, a + b] += 1
            pairs += 1

    curve_bad += sum(
        int(value > 3 * key[0]) for key, value in curve.items()
    )
    flat_bad += sum(
        int(value > 3 * key[0]) for key, value in flat.items()
    )

print("pair_bins", pairs, curve_bad, flat_bad, sep=",")

cases = 0
bad4 = 0
bad3 = 0
rotations = [(1, 0, 1), (3, 4, 5), (5, 12, 13), (8, 15, 17)]

for t in (1, 2, 4, 8, 16):
    for a, b, c in rotations:
        for sx, sy, x, y in product((-1, 1), repeat=4):
            width = abs(c * t * sx + 2 * (a * x + b * y))
            height = abs(c * t * t * sy + 2 * (a * y - b * x))
            cases += 1
            bad4 += int(width > 4 * c * t or height > 4 * c * t * t)
            bad3 += int(width > 3 * c * t or height > 3 * c * t * t)

print("closed_square", cases, bad4, bad3, sep=",")

assert scales == 861
assert even == 441 and odd == 420
assert scale_bad == 0 and index_bad == 0
assert pairs == 87381 and curve_bad == 0
assert flat_bad == 1740
assert cases == 320 and bad4 == 0 and bad3 == 24
