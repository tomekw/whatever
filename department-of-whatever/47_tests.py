"""Get perfect coverage by redefining success."""

results = [True, False, False, True]
print("Pass rate:", sum(results) / len(results))
print("Pass rate among passing tests:", sum(results) / results.count(True))
