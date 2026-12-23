"""Resolve a dinner conflict with Git."""

from difflib import ndiff

ours = "order pizza".split()
theirs = "order sushi".split()
print(*ndiff(ours, theirs), sep="\n")
print("Merged:", *dict.fromkeys(ours + theirs), "for two.")
