"""Solve the coffee bootstrap problem."""

needs = {"coffee": "clean mug", "clean mug": "energy", "energy": "coffee"}
task = "coffee"
for _ in range(3):
    print(task, "requires", needs[task])
    task = needs[task]
