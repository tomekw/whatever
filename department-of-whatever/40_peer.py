"""Simulate the third reviewer."""

from random import sample

for i, verdict in enumerate(
    sample(["accept", "minor edits"], 2) + ["repeat on a second universe"], 1
):
    print(i, verdict)
