"""Measure the effect of repeated observation on cheese."""

stock = ["mustard", "light"]
for attempt in range(1, 6):
    print("Look", attempt, "cheese" in stock)
print("Conclusion: try a sixth time.")
