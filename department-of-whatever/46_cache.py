"""Speed up a clock with memoization."""

from functools import lru_cache


@lru_cache(None)
def clock():
    from time import time_ns

    return time_ns()


print(clock(), clock(), clock())
print("Time frozen.", clock.cache_info())
