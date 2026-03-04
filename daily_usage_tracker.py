"""
Daily Usage Tracker
-------------------

What this script does:
- Runs at login/startup.
- Records each unique calendar day the laptop is used.
- Tracks:
    • Total days used
    • Current consecutive-day streak
- Shows a desktop notification with the current stats.
- Celebrates milestones at 30, 100, and 365 days.
- Stores data in a hidden file: ~/.usage_tracker.dat

How it works:
- Checks today's date.
- Compares it to the last recorded date.
- If today has not been counted yet:
      -> Increments total days
      -> Updates streak
      -> Saves new data
- Sends a Linux Mint notification using notify-send.

To enable auto-start (Linux Mint):
Menu → Startup Applications → Add
Command:
    python3 /full/path/to/daily_usage_tracker.py
"""

import os
import subprocess
from datetime import date, datetime

FILE_PATH = os.path.expanduser("~/.usage_tracker.dat")
today = str(date.today())

def notify(message):
    subprocess.run(["notify-send", "Laptop Usage Tracker", message])

# First-time setup
if not os.path.exists(FILE_PATH):
    total_days = 1
    streak = 1

    with open(FILE_PATH, "w") as f:
        f.write(f"{total_days}\n{streak}\n{today}")

    notify(f"Day 1 recorded.\nStreak: 1")

else:
    with open(FILE_PATH, "r") as f:
        lines = f.readlines()
        total_days = int(lines[0].strip())
        streak = int(lines[1].strip())
        last_date = lines[2].strip()

    if last_date != today:
        total_days += 1

        last = datetime.strptime(last_date, "%Y-%m-%d")
        current = datetime.strptime(today, "%Y-%m-%d")
        difference = (current - last).days

        if difference == 1:
            streak += 1
        else:
            streak = 1

        with open(FILE_PATH, "w") as f:
            f.write(f"{total_days}\n{streak}\n{today}")

        milestone = ""
        if total_days in [30, 100, 365]:
            milestone = f"\n🎉 Milestone reached: {total_days} days!"

        notify(
            f"New day logged.\nTotal days: {total_days}\nStreak: {streak}{milestone}"
        )

    else:
        notify(
            f"Already counted today.\nTotal days: {total_days}\nStreak: {streak}"
        )
