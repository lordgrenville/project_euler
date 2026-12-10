# Trick is to realise that the number of reduced proper fractions < 1 for n is the
# same as the number of numbers that are relatively prime to n, ie Euler's totient function
# from problem 69

from prob_69 import phi_range

n = 1_000_000
di = phi_range(n)
print(sum(di[n] for n in range(2, n + 1)))
