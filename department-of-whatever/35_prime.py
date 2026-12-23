"""Give prime numbers a social life."""

for n in range(2, 12):
    friends = [i for i in range(2, n) if n % i == 0]
    print(n, friends or "prefers a small circle")
