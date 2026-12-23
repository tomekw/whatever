"""Translate camelCase into actual snake case."""

import re, sys

text = sys.argv[1] if len(sys.argv) > 1 else "pleaseReviewMyCode"
print(re.sub("[A-Z]", lambda m: "_hiss_" + m[0].lower(), text))
