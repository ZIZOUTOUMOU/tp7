"""Alternative mapper: count every non-empty event type."""
import csv
import sys

for row in csv.reader(sys.stdin):
    if not row or row[0].strip() == "event_id" or len(row) != 5:
        continue
    event_type = row[2].strip()
    if event_type:
        print(f"{event_type}\t1")
