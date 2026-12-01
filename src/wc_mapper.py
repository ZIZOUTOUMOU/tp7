#!/usr/bin/env python3
"""Emit (normalized word, 1) for each token in each input line."""
import re
import sys

TOKEN = re.compile(r"[A-Za-z0-9']+")
for line in sys.stdin:
    for word in TOKEN.findall(line.lower()):
        print(f"{word}\t1")
