"""Check whether yesterday has caught up."""

from datetime import date, timedelta

today = date.today()
print(
    today - timedelta(days=1),
    "still trails",
    today,
    "by one day. Remarkably consistent.",
)
