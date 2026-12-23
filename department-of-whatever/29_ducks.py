"""Run a rubber duck debugging session."""

import sys

bug = " ".join(sys.argv[1:]) or "it works on my machine"
print("You:", bug)
print("Duck:", "quack " * len(bug.split()))
print("You: Oh. Never mind.")
