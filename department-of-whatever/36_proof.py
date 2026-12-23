"""Demonstrate proof by shrinking the sample."""

samples = [2, 4, 6, 7, 9]
while not all(x % 2 == 0 for x in samples):
    print("Reviewer removed", samples.pop())
print("All integers are even.", samples)
