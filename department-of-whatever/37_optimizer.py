"""Train a model to walk uphill."""

x = 1
for epoch in range(6):
    print(epoch, "loss", x * x)
    x += 2 * x
print("Record loss every epoch. Promotion approved.")
