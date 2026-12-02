from helpers import proper_divisors_sum

di = {n: proper_divisors_sum(n) for n in range(1, 1_000_000)}


def find_chain(n, d=di):
    chain = [n]
    while True:
        try:
            n = d[n]
        except KeyError:
            return chain
        if n in chain:
            return chain + [n]
        chain.append(n)


longest, max_length = [], 0
for n in range(1, 1000000):
    chain = find_chain(n)
    if chain[0] == chain[-1]:
        if len(chain) > max_length:
            longest, max_length = chain, len(chain)

print(min(longest))
