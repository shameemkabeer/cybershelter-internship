# Week 3 — Scripting, Automation & Version Control

Bash and Python scripting, automation with cron, and version control.

All scripts were written and run in a personal lab (VirtualBox + Kali Linux) against
authorised targets only — the local Host-only network and `scanme.nmap.org`, which the
Nmap project operates expressly to be scanned.

## Contents

| Day | Topic | Source |
|---|---|---|
| [Day 15](day-15/) | Bash Scripting Fundamentals | `scripts/` — 5 Bash scripts |
| [Day 16](day-16/) | Bash for Security Tasks | `scripts/recon.sh` |
| [Day 17](day-17/) | Python Fundamentals I | `programs/` — 5 Python programs |
| [Day 18](day-18/) | Python Fundamentals II | `programs/ip_validator.py` |

Each day folder also contains its daily report, and Days 15 and 16 include lecture notes.

## Running the scripts

### Day 15 — Bash fundamentals

```bash
cd week-3/day-15/scripts
chmod +x *.sh

./greet.sh                    # greets the current user
./02_filecheck.sh             # checks for test.txt and reports its size
./pingloop.sh                 # pings three hosts, reports up/down
./argcheck.sh Shameem         # validates a command-line argument
./reverse.sh hello            # reverses a string using a function
```

All five pass ShellCheck with zero warnings:

```bash
shellcheck ./*.sh && echo "ALL CLEAN - 0 warnings"
```

### Day 16 — Recon automation

```bash
cd week-3/day-16/scripts
chmod +x recon.sh
./recon.sh scanme.nmap.org
```

Runs `whois`, `nmap` and `dig` against the target, writing each result to
`recon_output/<target>_<timestamp>/` and appending the outcome to `recon.log`.
Requires `whois` (`sudo apt install -y whois`).

Scheduled with cron to run every ten minutes:

```
*/10 * * * * /home/shameem/day16/recon.sh scanme.nmap.org
```

Output directories and log files are excluded by `.gitignore`.

### Day 17 — Python fundamentals

```bash
cd week-3/day-17/programs

python3 01_prime.py           # prime checker
python3 02_reverse.py         # list reverser, without reverse()
python3 03_wordcount.py       # word frequency counter using a dictionary
python3 04_comprehension.py   # the prime finder rewritten as a comprehension
python3 05_input.py           # user input with exception handling
```

Each program is tested against at least two edge cases — empty input, single items,
and invalid types.

### Day 18 — IP validator

```bash
cd week-3/day-18/programs

python3 ip_validator.py --file ips.txt
python3 ip_validator.py --help
```

Validates each line of a file using Python's `ipaddress` module rather than a regular
expression, so malformed addresses such as `999.999.999.999` and `256.1.1.1` are
correctly rejected despite having the right shape. IPv6 is handled by the same code.
A missing file produces a clear message rather than a traceback.

## Tools used

Bash · ShellCheck · cron · Python 3 · `argparse` · `ipaddress` · Git ·
`whois`, `nmap`, `dig`
