"""Repair a palindrome with a full refund."""

import sys

s = sys.argv[1] if len(sys.argv) > 1 else "taco"
print(s if s == s[::-1] else s + s[::-1], "Return shipping included.")
