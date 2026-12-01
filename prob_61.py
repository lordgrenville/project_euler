# This took me a longish time. Tried quite a few brute force approaches
# before I realised that the solution is annoyingly long but not hard
# Basic idea: generate all the shape-numbers, filter out the four digits
# Cartesian product of all of them is ~30b, rather than generate all and check
# instead you pick a random order of the lists of shape-numbers, start with the first two
# find the paths, then pair that with the next list, find the paths, then the next...
# Then you do this for every permutation of the shape lists (6! = 720)
# You will find only one answer (though it appears many times since each order is a valid answer)

from functools import reduce
from itertools import permutations, product
from helpers import get_num_digits

triangles   = lambda n: n * (n + 1) / 2
squares     = lambda n: n**2
pentagons   = lambda n: n * (3 * n - 1) / 2
hexagonals  = lambda n: n * (2 * n - 1)
heptagonals = lambda n: n * (5 * n - 3) / 2
octagonals  = lambda n: n * (3 * n - 2)


def get_four_digit(func):
    n = 1
    li = []
    res = func(n)
    num_dig = get_num_digits(res)
    while num_dig < 5:
        n += 1
        res = func(n)
        num_dig = get_num_digits(res)
        if get_num_digits(res) < 4:
            continue
        if get_num_digits(res) > 4:
            return li
        li.append(int(res))


t, s, p, h, e, o = [get_four_digit(f) for f in [triangles, squares, pentagons, hexagonals, heptagonals, octagonals]]
shape_map = {"t": t, "s": s, "p": p, "h": h, "e": e, "o": o}


def check_cyclical(a: int, b: int) -> int | None:
    '''
    Take in a pair of four-digit numbers, split them into a1, a2, b1, b2
    If any are less than 10, reject since can't be cyclical
    Return 1 or 2 if they are cyclical, depending on order. Otherwise None 
    '''
    a_1, a_2, b_1, b_2 = a // 100, a % 100, b // 100, b % 100
    if any([x < 10 for x in [a_1, a_2, b_1, b_2]]):
        return None
    if a % 100 == b // 100:
        return 1
    if b % 100 == a // 100:
        return 2


def process_chain(*args):
    '''
    Take in an arbitrary number of shape-lists (we need 6) and get cyclical chains
    This does *not* check that beginning and end match - I just did that at the end
    (no reason not to, would be neater to do it here, just couldn't be bothered)
    '''
    if len(args) < 3:
        raise Exception("Needs at least three list inputs")
    chains = []
    alpha, beta = args[0], args[1]
    for a, b in product(alpha, beta):
        res = check_cyclical(a, b)
        if res == 1:
            chains.append([a, b])
        if res == 2:
            chains.append([b, a])

    for li in args[2:]:
        old_chains, chains = chains, []
        for c, n in product(old_chains, li):
            n_1, n_2 = n // 100, n % 100
            if (n_1 < 10) or (n_2 < 10):
                continue
            if c[-1] % 100 == n // 100:
                chains.append(c + [n])
    return chains


# check every permutation of the lists and get the cycles!
results = []
for i in permutations("tspheo"):
    results.append(process_chain(*[shape_map[k] for k in i]))

# find the ones that are truly cyclical (beginning and end match)
cycles = [chain for sl in results for chain in sl if chain[0] // 100 == chain[-1] % 100]
# sum it

print(cycles[0])
print(reduce(lambda x, y: x + y, cycles[0]))
