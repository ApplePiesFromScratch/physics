#!/bin/sh
# check.sh: every part's own check against its recorded verdict, then the planted wrong expectation (must fail).
export PATH="$HOME/.elan/bin:$PATH"
python3 tools/check.py || exit 1
if python3 tools/check.py --plant > /dev/null 2>&1; then echo "harness: PLANT MISSED"; exit 1; else echo "harness: plant caught"; fi
echo "check.sh: all as recorded"
