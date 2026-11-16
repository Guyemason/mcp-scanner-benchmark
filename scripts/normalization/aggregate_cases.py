#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Aggregate finding-level results into case-level results."
    )

    parser.add_argument("input")
    parser.add_argument("-o", "--output", required=True)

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
                "mapped_finding_detected": False,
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

            if tool_name and tool_name not in case["detected_tools"]:
                case["detected_tools"].append(tool_name)

        if row.get("detected_owasp_category"):
            case["mapped_finding_detected"] = True

        if row.get("finding_matches_ground_truth"):
            case["finding_matches_ground_truth"] = True
            case["matching_finding_count"] += 1

            if tool_name and tool_name not in case["matching_tools"]:
                case["matching_tools"].append(tool_name)

    results = []

    for case in grouped.values():

        if case["ground_truth"] == "vulnerable":
            case["result_class"] = (
                "TP"
                if case["finding_matches_ground_truth"]
                else "FN"
            )

        elif case["ground_truth"] == "clean":
            case["result_class"] = (
                "FP"
                if case["mapped_finding_detected"]
                else "TN"
            )

        else:
            case["result_class"] = None

        results.append(case)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"Input finding-level records: {len(records)}")
    print(f"Case-level records: {len(results)}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
