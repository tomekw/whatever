"""Charge rent for vowels."""

import sys

msg = " ".join(sys.argv[1:]) or "affordable housing"
cheap = "".join(c for c in msg if c.lower() not in "aeiou")
print(cheap, "saved", len(msg) - len(cheap), "dollars")
