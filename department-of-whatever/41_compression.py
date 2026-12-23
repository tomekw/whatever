"""Compress a novel to its length."""

import sys

novel = " ".join(sys.argv[1:]) or "Once upon a time"
print("Compressed:", len(novel))
print("Restored:", "?" * len(novel))
