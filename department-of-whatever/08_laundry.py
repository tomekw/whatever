"""Quantify the sock event horizon."""

from collections import Counter

load = Counter("RRBBGGG")
print("Pairs recovered:", sum(n // 2 for n in load.values()))
print("Missing persons:", [c for c, n in load.items() if n % 2])
