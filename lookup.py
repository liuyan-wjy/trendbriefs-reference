#!/usr/bin/env python3
"""Zero-dependency lookup helper for error codes and local AI hardware reference data."""
import json
import sys
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "data" / "reference.json").read_text(encoding="utf-8"))

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 lookup.py <code-or-keyword>")
        sys.exit(1)
    q = sys.argv[1].lower()
    hits = [item for item in DATA if q in json.dumps(item).lower()]
    print(json.dumps(hits, indent=2))

if __name__ == "__main__":
    main()
