#!/bin/bash
set -euo pipefail

# Day 15 - Script 4
# Takes a command-line argument and checks it was given

# edge case - no argument provided
if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <name>"
    exit 1
fi

name="$1"
echo "You entered: $name"
