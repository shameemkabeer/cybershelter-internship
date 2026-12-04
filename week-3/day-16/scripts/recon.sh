#!/bin/bash
set -euo pipefail

# Day 16 - Recon automation script
# Usage: ./recon.sh <target>

# edge case - no target given
if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <target>"
    exit 1
fi

target="$1"
timestamp=$(date +%Y-%m-%d_%H%M)
outdir="$HOME/day16/recon_output/${target}_${timestamp}"
logfile="$HOME/day16/recon.log"

mkdir -p "$outdir"

run_whois() {
    echo "[*] Running whois..."
    whois "$target" > "$outdir/whois.txt" 2>&1
}

run_nmap() {
    echo "[*] Running nmap..."
    nmap -F "$target" > "$outdir/nmap.txt" 2>&1
}

run_dig() {
    echo "[*] Running dig..."
    dig "$target" > "$outdir/dig.txt" 2>&1
}

main() {
    echo "[*] Recon started for $target"
    echo "[*] Output: $outdir"

    status=0
    run_whois || status=1
    run_nmap  || status=1
    run_dig   || status=1

    if [[ $status -eq 0 ]]; then
        echo "$(date) | $target | SUCCESS" >> "$logfile"
        echo "[+] Done - SUCCESS"
    else
        echo "$(date) | $target | FAILED" >> "$logfile"
        echo "[-] Done - FAILED"
    fi
}

main
