#!/usr/bin/env python3
"""Generate deterministic synthetic campus events for scale experiments."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEPARTMENTS = ("Computer Science", "Mathematics", "Physics")
EVENT_TYPES = ("check-in", "open-course", "library-entry")

parser = argparse.ArgumentParser()
parser.add_argument("rows", type=int, nargs="?", default=10000)
parser.add_argument("--output", default="data/campus_events_large.csv")
args = parser.parse_args()
if args.rows < 1:
    parser.error("rows must be positive")

path = Path(args.output)
path.parent.mkdir(parents=True, exist_ok=True)
start = datetime(2026, 11, 10, 7, 0, tzinfo=timezone.utc)
with path.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream)
    writer.writerow(("event_id", "student_id", "event_type", "department", "event_time"))
    for i in range(1, args.rows + 1):
        slot = (i - 1) % 12
        event_type = "check-in" if slot < 9 else EVENT_TYPES[1 + (slot % 2)]
        department = DEPARTMENTS[(i - 1) % len(DEPARTMENTS)]
        student = f"S{100 + ((i - 1) % 900):03d}"
        timestamp = start + timedelta(seconds=i * 37)
        writer.writerow((i, student, event_type, department,
                         timestamp.isoformat(timespec="seconds").replace("+00:00", "Z")))
print(f"Wrote {args.rows} synthetic rows to {path}")
