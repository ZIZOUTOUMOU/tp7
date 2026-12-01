#!/usr/bin/env python3
"""Pass each mapper record through unchanged (record-level output)."""
import sys

for line in sys.stdin:
    sys.stdout.write(line)
