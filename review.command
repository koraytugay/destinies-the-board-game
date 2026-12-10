#!/bin/sh
# Double-click to open the review page. No Claude needed.
cd "$(dirname "$0")" && exec python3 -I tool.py serve
