#!/usr/bin/env python3

import argparse
import csv
import json
from pathlib import Path


def load_ground_truth(path):
    data = {}

    with Path(path).open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            data[row["test_id"].strip()] = {
                "ground_truth": row["ground_truth"].strip(),
                "owasp_categories": [
                    x.strip()
                    for x in row["owasp_categories"].split(";")
                    if x.strip()
                ]
            }

    return data


def load_finding_mappings(path):
    mappings = {}

    with Path(path).open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            key = (
                row["scanner_name"].strip(),
                row["finding_name"].strip()
            )

            mappings[key] = row["owasp_category"].strip()

    return mappings


def main():
    parser = argparse.ArgumentParser(
        description="Score normalized scanner findings against benchmark ground truth."
    )

    parser.add_argument("input")
    parser.add_argument("--ground-truth", required=True)
    parser.add_argument("--finding-mappings", required=True)
    parser.add_argument("-o", "--output", required=True)

    args = parser.parse_args()

    with Path(args.input).open("r", encoding="utf-8") as f:
        records = json.load(f)

    truth = load_ground_truth(args.ground_truth)
    mappings = load_finding_mappings(args.finding_mappings)

    for row in records:
        test_id = row.get("test_id")
        scanner = row.get("scanner_name")
        finding = row.get("finding_name")

        gt = truth.get(test_id)

        if not gt:
            row["expected_owasp_category"] = None
            row["detected_owasp_category"] = None
            row["finding_matches_ground_truth"] = False
            row["result_class"] = None
            continue

        expected = gt["owasp_categories"]
        detected = mappings.get((scanner, finding))

        if gt["ground_truth"] == "vulnerable":
            match = bool(
                detected and
                detected in expected
            )

            result_class = "TP" if match else "FN"

        elif gt["ground_truth"] == "clean":
            match = False

            # Any finding mapped to an OWASP category
            # on a clean control is a false positive.
            result_class = "FP" if detected else "TN"

        else:
            match = False
            result_class = None

        row["expected_owasp_category"] = (
            ";".join(expected) if expected else None
        )

        row["detected_owasp_category"] = detected
        row["ground_truth"] = gt["ground_truth"]
        row["finding_matches_ground_truth"] = match
        row["result_class"] = result_class

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    print(f"Scored {len(records)} records.")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
