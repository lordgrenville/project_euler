from functools import reduce
from itertools import product
from helpers import get_digits, get_n_digit

with open("0098_words.txt") as f:
    words = f.read().replace('"', "").split(",")
    words = sorted(words, key=len, reverse=True)

all_words = [(a, b) for a, b in product(words, words) if (a != b) & (sorted(a) == sorted(b))]

squares = lambda n: n**2
li = get_n_digit(squares, 5)
# for the longer ones, it took too long to get all the combos, so I relied on knowing
# that they needed to have every digit be unique
# li = [n for n in li if len(set(get_digits(n))) == 9]
num_pairs = [
    (a, b)
    for a, b in product(li, li)
    if (a != b) & (sorted(get_digits(a)) == sorted(get_digits(b)))
]


def get_pair_shift(pair):
    """
    Returns an integer showing the shift in an anagram pair
    eg for (TRACE, CRATE), maps TRACE to 12345 and returns 42315 (CRATE)
    Works for number-anagrams as well
    """
    assert len(pair) == 2
    a, b = pair
    if isinstance(a, int):
        a, b = get_digits(a)[::-1], get_digits(b)[::-1]
    di = dict(zip(a, range(1, len(a) + 1)))
    return reduce(lambda x, y: x * 10 + y, map(lambda x: di[x], b))


# just did one length at a time, working down till i got to fives
fives = [p for p in all_words if len(p[0]) == 5]
orders = [get_pair_shift(p) for p in fives]

for pair in num_pairs:
    order = get_pair_shift(pair)
    if get_pair_shift(pair) in orders:
        print(pair)
