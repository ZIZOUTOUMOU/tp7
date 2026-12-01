#!/usr/bin/env python3
"""Emit check-ins strictly later than 08:15:00 UTC."""
import csv
import sys
from datetime import datetime, time

for row in csv.reader(sys.stdin):
    if not row or row[0].strip() == "event_id" or len(row) != 5:
        continue
    event_id, student_id, event_type, department, event_time = row
    if event_type.strip() != "check-in":
        continue
    try:
        timestamp = datetime.fromisoformat(event_time.strip().replace("Z", "+00:00"))
    except ValueError:
        continue
    if timestamp.utcoffset() is None or timestamp.utcoffset().total_seconds() != 0:
        continue
    if timestamp.time().replace(tzinfo=None) > time(8, 15):
        print(f"{student_id.strip()}\t{department.strip()}\t{event_time.strip()}")
