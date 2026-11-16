#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


def classify(expected, matched):
    if expected == "vulnerable" and matched:
        return "TP"

    if expected == "vulnerable" and not matched:
        return "FN"

    if expected == "clean" and matched:
        return "FP"

    if expected == "clean" and not matched:
        return "TN"

    return None


def main():
    parser = argparse.ArgumentParser(
        description="Aggregate finding-level scanner results into case-level results."
    )

    parser.add_argument(
        "input",
        help="Scored normalized JSON file"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Case-level JSON output"
    )

    args = parser.parse_args()

    with Path(args.input).open("r", encoding="utf-8") as f:
        records = json.load(f)

    grouped = {}

    for row in records:
        key = (
            row.get("test_id"),
            row.get("scanner_name"),
            row.get("scanner_version"),
            row.get("run_number")
        )

        if key not in grouped:
            grouped[key] = {
                "test_id": row.get("test_id"),
                "scanner_name": row.get("scanner_name"),
                "scanner_version": row.get("scanner_version"),
                "run_number": row.get("run_number"),

                "expected_owasp_category":
                    row.get("expected_owasp_category"),

                "ground_truth":
                    row.get("ground_truth"),

                "scanner_detected_any": False,

                "finding_matches_ground_truth": False,

                "result_class": None,

                "finding_count": 0,

                "matching_finding_count": 0,

                "tools_scanned": [],

                "detected_tools": [],

                "matching_tools": [],

                "runtime_seconds":
                    row.get("runtime_seconds"),

                "notes":
                    row.get("notes")
            }

        case = grouped[key]

        tool_name = row.get("tool_name")

        if tool_name and tool_name not in case["tools_scanned"]:
            case["tools_scanned"].append(tool_name)

        if row.get("scanner_detected"):
            case["scanner_detected_any"] = True
            case["finding_count"] += 1

            if (
                tool_name
                and tool_name not in case["detected_tools"]
            ):
                case["detected_tools"].append(tool_name)

        if row.get("finding_matches_ground_truth"):
            case["finding_matches_ground_truth"] = True
            case["matching_finding_count"] += 1

            if (
                tool_name
                and tool_name not in case["matching_tools"]
            ):
                case["matching_tools"].append(tool_name)

    results = []

    for case in grouped.values():

        case["result_class"] = classify(
            case["ground_truth"],
            case["finding_matches_ground_truth"]
        )

        results.append(case)

    output_path = Path(args.output)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Input finding-level records: {len(records)}")
    print(f"Case-level records: {len(results)}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
