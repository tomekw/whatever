"""Simulate breakfast under a carpet tariff."""

from random import random

floor = random()
print(
    f"Carpet price: {floor*500:.2f} per yard. Toast landed",
    "butter down" if random() < floor else "on the cat.",
)
