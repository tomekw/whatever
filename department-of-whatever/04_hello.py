"""Give the root vegetable admin rights."""

import sys

user = sys.argv[1] if len(sys.argv) > 1 else "potato"
print(
    "Hello, World!" if user in ("root", "carrot") else "Simulated denial. Try carrot."
)
