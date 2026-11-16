#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


def load_records(path):
    with Path(path).open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError(f"{path} does not contain a JSON list.")

    return data


def main():
    parser = argparse.ArgumentParser(
        description="Merge normalized scanner JSON files."
    )

    parser.add_argument(
        "inputs",
        nargs="+",
        help="Normalized JSON files to merge"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Combined normalized JSON output"
    )

    args = parser.parse_args()

    combined = []

    for input_file in args.inputs:
        records = load_records(input_file)
        combined.extend(records)

        print(f"{input_file}: {len(records)} records")

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(combined, f, indent=2)

    print(f"Combined records: {len(combined)}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
