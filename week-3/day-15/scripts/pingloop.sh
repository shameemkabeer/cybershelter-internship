#!/bin/bash
set -euo pipefail

# Day 15 - Script 3
# Pings a list of IP addresses and reports which are up

for ip in 127.0.0.1 8.8.8.8 192.168.99.99; do

    # edge case - ping fails, catch it instead of stopping the script
    status=0
    ping -c1 -W2 "$ip" > /dev/null || status=$?

    if [[ $status -eq 0 ]]; then
        echo "$ip is up"
    else
        echo "$ip is down"
    fi

done
