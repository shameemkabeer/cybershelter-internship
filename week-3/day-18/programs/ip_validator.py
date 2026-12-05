# Day 18 - IP Validator
# Reads a file of IP addresses and reports which are valid

import argparse
import ipaddress
import os


def validate_file(filename):

    # edge case - file does not exist
    if not os.path.exists(filename):
        print(f"Error: file not found - {filename}")
        return

    valid = []
    invalid = []

    # open() as a context manager - closes the file automatically
    with open(filename) as f:
        for line in f:

            # remove the newline at the end
            line = line.strip()

            # skip blank lines
            if line == "":
                continue

            # ip_address() raises ValueError if the line is not a real IP
            try:
                ipaddress.ip_address(line)
                valid.append(line)
            except ValueError:
                invalid.append(line)

    print(f"Valid addresses: {len(valid)}")
    for ip in valid:
        print(f"  {ip}")

    print(f"Invalid entries: {len(invalid)}")
    for ip in invalid:
        print(f"  {ip}")


parser = argparse.ArgumentParser(description="Checks a file of IP addresses")
parser.add_argument("--file", required=True, help="file with one IP per line")
args = parser.parse_args()

validate_file(args.file)
