# Asked Wolfram Alpha for the integer partitions of 100: https://www.wolframalpha.com/input?i=Partitions+of+100
# Removed 1 for the trivial case of 100 = 100 (since the question specifies sets of 2 or more summands)
# TODO: solve this algorithmically. prob 31 is the basis for it, it is change-making when you have a coin of every natural number
#
# Update: Oh man this was lazy...after solving problem 78, I'm copying that solution to here


pentagonals = lambda n: n * (3 * n - 1) // 2


def generalised_pentagonal(n: int) -> int:
    new_n = n // 2
    if n % 2 == 0:
        new_n *= -1
    else:
        new_n += 1
    return pentagonals(new_n)


gen_pen = list(map(generalised_pentagonal, range(100)))
map_signs = lambda li: [-1 if (i % 4) > 1 else 1 for i in range(len(li))]

partitions = {0: 1}
n = 1
for n in range(1, 101):
    summands = []
    term = 1
    while n - gen_pen[term] >= 0:
        summands.append(n - gen_pen[term])
        term += 1
    partitions[n] = sum(partitions[x] * y for (x, y) in zip(summands, map_signs(summands)))

print(partitions[100] - 1)

