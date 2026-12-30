# We rely on Euclid's formula: https://en.wikipedia.org/wiki/Pythagorean_triple#Generating_a_triple
# Given any integers m > n > 0, we can generate a "primitive" triple - it doesn't generate all of them
# To get all, scale each primitive by every integer k
# We do this lazily until sum exceeds our target (1.5M), dedupe, sum, and count numbers appearing only once

from collections import Counter
from itertools import combinations


def gen_primitive_pythagorean_triples(m, n):
    assert m > n > 0, "m > n > 0 doesn't obtain!"
    return (m**2 - n**2, 2 * m * n, m**2 + n**2)


m, n = 2, 1
while sum(gen_primitive_pythagorean_triples(m, n)) <= 1_500_000:
    m += 1  # we get m = 866 fyi

all_triples = []
primitives = [gen_primitive_pythagorean_triples(b, a) for (a, b) in combinations(range(1, m), 2)]
primitives = [sorted(t) for t in primitives]

for triple in primitives:
    k = 1
    trip_sum = 0
    while trip_sum <= 1_500_000:
        tr = tuple(map(lambda x: x * k, triple))
        trip_sum = sum(tr)
        all_triples.append(tuple(sorted(tr)))
        k += 1

di = Counter([sum(tr) for tr in set(all_triples)])
print(len([k for k, v in di.items() if (v < 2) & (k <= 1_500_000)]))
