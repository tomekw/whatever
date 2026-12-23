"""Minimize calories by changing units."""

for unit, scale in [("cal", 1), ("kcal", 1000), ("Mcal", 1000000)]:
    print(420000 / scale, unit, "same donut")
