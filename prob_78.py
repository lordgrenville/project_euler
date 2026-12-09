# Another one of those that seems very hard until you found out Euler found a formula for it
# Basic idea is you need to generate the *generalised pentagonal numbers*
#
# Then p(n) is an infinite series of n - minus all the gen pen (with the sign alternating every two)
# But p(0) = 1 and p(n) is 0 for any n < 0, so you only need to look at the gen pen smaller than or equal to n
#
# Would have been nice to have an infinite lazy list of gen pens like in Haskell, but I just generated first 1k
# https://en.wikipedia.org/wiki/Pentagonal_number_theorem#Relation_with_partitions

pentagonals = lambda n: n * (3 * n - 1) // 2


def generalised_pentagonal(n: int) -> int:
    new_n = n // 2
    if n % 2 == 0:
        new_n *= -1
    else:
        new_n += 1
    return pentagonals(new_n)


gen_pen = list(map(generalised_pentagonal, range(1000)))
map_signs = lambda li: [-1 if (i % 4) > 1 else 1 for i in range(len(li))]

partitions = {0: 1}
n = 1
while True:
    summands = []
    term = 1
    while n - gen_pen[term] >= 0:
        summands.append(n - gen_pen[term])
        term += 1
    partitions[n] = sum(partitions[x] * y for (x, y) in zip(summands, map_signs(summands))) # 
    if partitions[n] % 1_000_000 == 0:  # bingo!
        break
    n += 1

print(n)
