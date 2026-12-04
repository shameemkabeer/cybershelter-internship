#!/bin/bash
set -euo pipefail

# Day 15 - Script 5
# Uses a function to reverse a string

reverse_string() {
    echo "$1" | rev
}

# edge case - no argument provided
if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <text>"
    exit 1
fi

reverse_string "$1"
