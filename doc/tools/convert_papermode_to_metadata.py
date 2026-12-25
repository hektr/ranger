#!/usr/bin/env python
"""
usage: ./convert_papermode_to_metadata.py

This script converts the .paperinfo CSV file in the current directory to an
equivalent .metadata.json file.

ranger used to store metadata in .paperinfo files, but that format was rather
limited, so .metadata.json files were introduced.
"""


import csv
import json
import os
import sys

FIELDS = ["name", "year", "title", "authors", "url"]


def replace(source, target):
    if not os.path.exists(source):
        print(f"Source file `{source}' doesn't exist, skipping.")
        return

    # Ask for user confirmation if the target file already exists
    if os.path.exists(target):
        sys.stdout.write("Warning: target file `%s' exists! Overwrite? [y/N]")
        userinput = input()
        if not (userinput.startswith("y") or userinput.startswith("Y")):
            print(f"Skipping file `{source}'")
            return

    result = {}

    # Read the input file and convert it to a dictionary
    # pylint: disable=unspecified-encoding
    with open(".paperinfo") as infile:
        reader = csv.reader(infile, skipinitialspace=True)
        for lineno, row in enumerate(reader):
            if len(row) != len(FIELDS):
                print(f"skipping invalid row `{row}' on line {lineno}")
                continue
            name = row[0]
            entry = {}

            # Filling up the resulting entry dict
            for i, column in enumerate(row[1:]):
                if column:
                    entry[FIELDS[i + 1]] = column

            # Adding the dict if it isn't empty
            if entry:
                result[name] = entry

    # Write the obtained dictionary into the target file
    if result:
        # There's no way to specify encoding in 2.x even though in this case we
        # could choose to write in UTF-8.
        # pylint: disable=unspecified-encoding
        with open(".metadata.json", "w") as outfile:
            json.dump(result, outfile, indent=2)
    else:
        print(f"Skipping writing `{target}' due to a lack of data")


if __name__ == "__main__":
    if {'--help', '-h'} & set(sys.argv[1:]):
        print(__doc__.strip())
    else:
        replace(".paperinfo", ".metadata.json")
