#!/usr/bin/env python3
"""Count valid check-in records by department; skip headers/bad rows."""
import csv
import sys

for row in csv.reader(sys.stdin):
    if not row or row[0].strip() == "event_id" or len(row) != 5:
        continue
    event_id, student_id, event_type, department, event_time = row
    if event_type.strip() == "check-in" and department.strip():
        print(f"{department.strip()}\t1")
