"""Give the terminal a standing ovation."""

import sys

cast = sys.argv[1:] or ["stdin", "stdout", "stderr"]
for i, actor in enumerate(cast, 1):
    print(actor, "clap " * min(i, 10))
print("No terminals were harmed. One was slightly embarrassed.")
