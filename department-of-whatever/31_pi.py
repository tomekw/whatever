"""Issue a receipt for a slice of pi."""

import math

for people in (1, 3, 7):
    print(
        people,
        "guests. Each gets",
        round(math.pi / people, 4),
        "radians of dessert. Half the circle remains.",
    )
