"""Compare direct Poisson enumeration to a signed series with tail control."""

from itertools import product
from math import exp, factorial, fsum, sqrt


def sign(s):
    return -1 if s < 0 and s % 2 else 1


def poisson(rate):
    return [exp(-rate) * rate**k / factorial(k) for k in range(17)]


rates = (5/24, 5/8, 3/5, 1/5)
p, q, r, t = map(poisson, rates)
total = corrected = plain = 0.0
for i, j, k, l in product(range(17), repeat=4):
    mass = p[i] * q[j] * r[k] * t[l]
    parity = (-1)**(i+k)
    total += mass
    plain += parity * mass
    corrected += sign(i+j-k-l) * parity * mass

assert abs(total - 1) < 1e-11
series = exp(-49/30) * fsum((5/12)**i * (-2/5)**j * sign(i-j) /
                            (factorial(i)*factorial(j))
                            for i in range(7) for j in range(7-i))
tail = exp(-49/60) * (49/60)**7 / factorial(7)
assert abs(series - corrected) < tail
assert series - tail > 0.34612 and tail < 0.000022
assert plain < exp(-sqrt(2)) < 0.244
print(f"Series {series:.9f} ± {tail:.9f}, corrected {corrected:.9f}, plain {plain:.9f}. OK")
