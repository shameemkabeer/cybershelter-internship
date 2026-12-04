#!/bin/bash
set -euo pipefail

# Day 15 - Script 2
# Checks if a file exists and reports its size

filename="test.txt"

if [[ -f "$filename" ]]; then
    size=$(stat -c%s "$filename")
    echo "$filename exists and is $size bytes"
else
    # edge case - file not found
    echo "File not found: $filename"
    exit 1
fi
