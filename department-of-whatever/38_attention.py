"""Allocate attention during a lecture."""

from math import exp

scores = {"slides": 1, "clock": 3, "pigeon": 9}
total = sum(map(exp, scores.values()))
for item, score in scores.items():
    print(item, f"{exp(score)/total:.2%}")
