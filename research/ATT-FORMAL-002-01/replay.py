"""Reproduce Issue #25 with exact arithmetic. Run python -ISB replay.py.
Uses no contributor code. Target and expected values from Calibrated Ghosts
b1dbce0488367a7a2a3d2fab9264f4060af8319d/data/split/README.md sections 1-3.
"""
from fractions import Fraction as Q
from math import comb
from itertools import product
from functools import cache

if not __debug__:
    raise RuntimeError("Assertions required")
pairs = list(product(range(11), repeat=2))


# Pascal recurrence for a block with possibly unequal success probabilities.
def distribution(ps):
    v = [Q(1)]
    for p in ps:
        v = [u*(1-p)+w*p for u, w in zip(v+[0], [0]+v)]
    assert sum(v) == 1
    return v


@cache
def block(p):
    v = distribution([p]*10)
    assert v == [comb(10, j)*p**j*(1-p)**(10-j) for j in range(11)]
    return v


# The combinatorial factor on the holdout side cancels in the ratio.
def signed(p, i, j):
    return block(Q(i+1, 12))[j] - 20*block(p)[j]


def reject(difference):
    return difference > 0


assert [reject(v) for v in (-1, 0, 1)] == [False, False, True]
assert reject(signed(Q(0), 0, 1)) and reject(signed(Q(1), 10, 9))


@cache
def rejected(p):
    return frozenset((i, j) for i, j in pairs if reject(signed(p, i, j)))


def prob(p, event):
    v = block(p)
    return sum(v[i]*v[j] for i, j in event)


expected = [(0, 110), (Q(60004861311641819, 50000000000000000000), 58),
            (Q(90016097329, 95367431640625), 37),
            (Q(33254699578980237, 50000000000000000000), 22),
            (Q(65672259757, 95367431640625), 14), (Q(83, 262144), 10)]
grid_bits = 0
for a in range(11):
    p = Q(a, 10)
    e = rejected(p)
    assert all(signed(p, i, j) != 0 for i, j in pairs)
    assert (prob(p, e), len(e)) == expected[min(a, 10-a)]
    assert {(10-i, 10-j) for i, j in e} == rejected(1-p)
    value = prob(p, e)
    grid_bits = max(grid_bits, value.numerator.bit_length(), value.denominator.bit_length())
    print(p, value, len(e))
print('largest reduced grid component, bits', grid_bits)
assert (0, 0) not in rejected(Q(0)) and (10, 10) not in rejected(Q(1))


# Bernstein coefficients of a fixed event on [0, 1], via total successes.
def coeffs(e):
    c = [0]*21
    for i, j in e:
        c[i+j] += comb(10, i)*comb(10, j)
    return [Q(w, comb(20, k)) for k, w in enumerate(c)]


# Blossom evaluated at m copies of b and 20-m copies of a. Equivalently
# mix each trial's probability independently between a and b. Averaging
# over the random positions gives uniform placements given total successes.
def bound(a, b):
    # Each holdout mass is unimodal, so its minimum is at an endpoint.
    c = coeffs(rejected(a) | rejected(b))
    return max(sum(x*y for x, y in zip(c, distribution([b]*m+[a]*(20-m))))
               for m in range(21))


def certify(a, b, depth=0):
    u = bound(a, b)
    if u < Q(187, 10000):
        return [u]
    assert depth < 20
    mid = (a+b)/2
    return certify(a, mid, depth+1)+certify(mid, b, depth+1)


a, b = Q(19, 10000), Q(1, 500)
limits = certify(Q(0), a)+certify(b, Q(1, 2))
assert max(limits) < Q(18487, 10**6)
print("exterior pieces, upper bound", len(limits), max(limits))
E, F = rejected(a), rejected(b)
assert all(signed(t, i, j) != 0 for t in (a, b) for i, j in pairs)
assert F < E and E-F == {(0, 1)} and len(E) == 95
assert all(j > 0 and Q(j, 10) > b and Q(i+j, 20) > b for i, j in E)
assert all(signed(b, i, 0) < 0 for i in range(11))
# The submitted decimal bracket is narrowed by integer search on a finer mesh.
d = 10**26
lower, upper = 193763783445971*10**9, 193763783445972*10**9


def poly(n):
    return 20*12**10*n*(d-n)**9 - 11**9*d**10


while upper - lower > 1:
    m = (lower+upper)//2
    if poly(m) < 0:
        lower = m
    else:
        upper = m
assert poly(lower) < 0 < poly(upper)
print("root bracket numerators at 10^26", lower, upper)
lo, hi = Q(lower, d), Q(upper, d)
assert a < lo < hi < b and rejected(lo) == E and rejected(hi) == F
assert prob(b, F) < Q(187, 10000) < prob(lo, E)
for t in (lo, hi):
    assert prob(t, E)-prob(t, F) == 10*t*(1-t)**19
    assert Q(1865, 100000) < 10*t*(1-t)**19 < Q(1875, 100000)


def check(name, x, y, v):
    assert Q(v, 10**17) < x < y < Q(v+1, 10**17)
    print(name, "strict enclosure /10^17", v, v+1)


check("root", lo, hi, 193763783445971)
check("limit", prob(lo, E), prob(hi, E), 1884255168295019)
check("at tie", prob(lo, F), prob(hi, F), 16721273090798)
check("infimum", 1-prob(hi, E), 1-prob(lo, E), 98115744831704980)
print("All checks passed")
