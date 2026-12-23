"""Run a monochrome ink dependency check."""

ink = dict(black=100, cyan=0, yellow=90)
print("Cannot print blank page. Missing:", min(ink, key=ink.get))
