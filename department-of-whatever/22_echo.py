"""Let a canyon lose interest."""

import sys

words = sys.argv[1:] or "I have a very important announcement".split()
while words:
    print(*words)
    words = words[1:]
print("k")
