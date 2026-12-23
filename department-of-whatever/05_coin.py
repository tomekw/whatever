"""Train a coin oracle on tomorrow's data."""

import random

test = random.choices("HT", k=16)
print("Prediction:", "".join(test))
print("Actual:    ", "".join(test))
print("Please keep the order of these slides.")
