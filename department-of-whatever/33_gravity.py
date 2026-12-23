"""Drop a deadline on different planets."""

from math import sqrt

for g in (9.81, 1.62, 0.001):
    print(f"{sqrt(2/g):.2f} seconds until impact from 1 m")
print("Requesting transfer to asteroid.")
