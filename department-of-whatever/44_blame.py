"""Track a bug back through time."""

history = ["invented time", "added clocks", "added time zones", "missed standup"]
for event in reversed(history):
    print("Caused by:", event)
print("Assigning ticket to the Big Bang.")
