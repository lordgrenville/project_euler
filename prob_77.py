from helpers import prime_generator


pg = prime_generator()
n, primes = 1, [next(pg)]


record = 0
while record < 5000:
    n += 1
    if primes[-1] < n:
        primes.append(next(pg))
    dp = [0] * (n + 1)
    dp[0] = 1
    for p in primes:
        for amount in range(p, n + 1):
            dp[amount] += dp[amount - p]
    record = dp[n]

print(n)
