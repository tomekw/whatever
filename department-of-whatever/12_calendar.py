"""Find the next Monday and file an appeal."""

from datetime import date, timedelta

now = date.today()
print(
    "Next hearing:",
    now + timedelta(days=7 - now.weekday()),
    "Same charges as last week.",
)
