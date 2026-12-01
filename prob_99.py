from math import log

# the trick here is that the numbers are too big to calculate, but if a^b > c^d, then so is log(a^b) = b * log(a)

with open("0099_base_exp.txt") as f:
    pairs = [[int(a), int(b)] for a, b in [line.strip().split(",") for line in f.readlines()]]

pairs = [b * log(a) for a, b in pairs]

# add 1 because Python is zero-indexed
print(pairs.index(max(pairs)) + 1)
