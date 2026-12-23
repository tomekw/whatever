"""Calculate the cost of cutting more slices."""

from math import pi

for slices in (4, 8, 16):
    print(
        slices,
        "slices,",
        round(slices * (pi * 6**2 / slices)),
        "square inches. Growth team fired.",
    )
