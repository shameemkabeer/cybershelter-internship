# Day 20 - API Report
# Calls a public REST API, reads the JSON response, and prints 5 fields
#
# The same request with curl:
#   curl -s https://pypi.org/pypi/requests/json

import argparse
import requests


def get_report(package):

    url = f"https://pypi.org/pypi/{package}/json"

    try:
        # timeout stops the script hanging forever on a dead server
        response = requests.get(url, timeout=10)

    # failure 1 - the server never answered
    except requests.exceptions.Timeout:
        print("Error: the request timed out")
        return

    # failure 2 - no network, or the server could not be reached
    except requests.exceptions.RequestException:
        print("Error: could not reach the server")
        return

    # failure 3 - the server answered, but not with 200
    if response.status_code != 200:
        print(f"Error: the API returned status {response.status_code}")
        return

    # turn the JSON text into a Python dictionary
    data = response.json()

    # the fields we want are nested inside "info"
    info = data["info"]

    print(f"Package:   {info['name']}")
    print(f"Version:   {info['version']}")
    print(f"Summary:   {info['summary']}")
    print(f"Requires:  Python {info['requires_python']}")
    print(f"URL:       {info['package_url']}")


parser = argparse.ArgumentParser(description="Prints a report for a Python package")
parser.add_argument("--package", required=True, help="the package name to look up")
args = parser.parse_args()

get_report(args.package)
