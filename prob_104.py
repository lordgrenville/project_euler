# only need to store the last 2. only need to check the suffix first, and then the prefix
from math import ceil, log10
from helpers import get_digits

fib_set = [1, 1]
counter = 2

while True:
    counter += 1
    new_fib = sum(fib_set)
    fib_set = [fib_set[-1], new_fib]
    # print(new_fib)
    if new_fib >= 123456789:
        suffix = new_fib % 1000000000
        if sorted(get_digits(suffix)) == [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            prefix = new_fib // 10 ** (ceil(log10(new_fib)) - 9)
            if sorted(get_digits(prefix)) == [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                break
print(counter)
