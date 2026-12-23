"""Model the supermarket lane switch."""

a, b = 8, 2
for _ in range(4):
    print("My lane", a, "other lane", b)
    a, b = b + 7, a - 1
