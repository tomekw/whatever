"""Estimate one plus one by throwing darts."""

import random

hits = sum(random.random() < 0.5 for _ in range(10000))
print("1 + 1 =", 4 * hits / 10000, "pending replication")
