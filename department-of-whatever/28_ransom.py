"""Find out who stole the spaces."""

import sys

text = " ".join(sys.argv[1:]) or "we have your whitespace"
print(text.replace(" ", ""))
print("Deposit", text.count(" "), "tabs for their safe return.")
