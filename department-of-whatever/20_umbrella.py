"""Predict weather from umbrella ownership."""

import sys

packed = "umbrella" in sys.argv
print("Clear until you put it down." if packed else "Rain starting halfway to work.")
