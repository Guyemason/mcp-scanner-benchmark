#!/usr/bin/env python3

import argparse
import csv
import json
from pathlib import Path


def load_ground_truth(csv_path):
    ground_truth = {}

    with Path(csv_path).open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            test_id = row["test_id"].strip()

            ground_truth[test_id] = {
                "ground_truth": row["ground_truth"].strip(),
                "owasp_categories": row["owasp_categories"].strip(),
                "mapping_status": row["mapping_status"].strip(),
                "case_name": row["case_name"].strip(),
                "notes": row["notes"].strip(),
            }

    return ground_truth


def classify_result(expected, detected):
    if expected == "vulnerable" and detected:
        return "TP"

    if expected == "vulnerable" and not detected:
        return "FN"

    if expected == "clean" and detected:
        return "FP"

    if expected == "clean" and not detected:
        return "TN"

    return None


def main():
    parser = argparse.ArgumentParser(
        description="Apply benchmark ground truth to normalized scanner results."
    )

    parser.add_argument(
        "input",
        help="Normalized scanner JSON file"
    )

    parser.add_argument(
        "--ground-truth",
        required=True,
        help="Ground-truth CSV file"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Output JSON file"
    )

    args = parser.parse_args()

    with Path(args.input).open("r", encoding="utf-8") as f:
        records = json.load(f)

    ground_truth = load_ground_truth(args.ground_truth)

    matched = 0
    unmatched = 0

    for row in records:
        test_id = row.get("test_id")

        if test_id not in ground_truth:
            row["notes"] = (
                (row.get("notes") or "")
                + f" Ground truth not found for test_id={test_id}."
            ).strip()

            unmatched += 1
            continue

        truth = ground_truth[test_id]

        row["owasp_category"] = (
            truth["owasp_categories"] or None
        )

        row["ground_truth"] = truth["ground_truth"]

        row["result_class"] = classify_result(
            truth["ground_truth"],
            bool(row.get("scanner_detected"))
        )

        if truth["mapping_status"] == "needs_review":
            extra_note = "Ground-truth OWASP mapping requires review."

            existing = row.get("notes") or ""

            row["notes"] = (
                f"{existing} {extra_note}"
            ).strip()

        matched += 1

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    print(f"Matched records: {matched}")
    print(f"Unmatched records: {unmatched}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
