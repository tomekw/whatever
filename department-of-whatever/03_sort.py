"""Interview every possible ordering."""

from itertools import permutations

pool = list(permutations("edcba"))
print(len(pool), "applicants. One alphabetical hire:", "".join(min(pool)))
