#!/usr/bin/env python3
"""convert unix timestamp to human-readable date"""

import sys
from datetime import datetime

if len(sys.argv) < 2 or "--help" in sys.argv:
    print("timestamp-converter: convert unix timestamp to date")
    print("usage: timestamp-converter <timestamp>")
    print("example: timestamp-converter 1609459200")
    sys.exit(0)

ts = int(sys.argv[1])
dt = datetime.fromtimestamp(ts)
print(dt.strftime('%Y-%m-%d %H:%M:%S'))
