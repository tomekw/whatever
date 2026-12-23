"""Convert snooze taps to time travel."""

from datetime import datetime, timedelta

alarm = datetime.now().replace(hour=7, minute=0)
for n in (0, 1, 2, 17):
    print(
        (alarm + timedelta(minutes=9 * n)).strftime("%H:%M"), "just five more minutes"
    )
