#!/bin/bash
set -euo pipefail

# Day 15 - Script 1
# Greets the user by their username

username=$(whoami)

# edge case - username came back empty
if [[ -z "$username" ]]; then
    echo "Could not find username"
    exit 1
fi

echo "Hello, $username!"
