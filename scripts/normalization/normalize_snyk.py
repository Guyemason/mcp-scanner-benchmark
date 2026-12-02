#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


SCANNER_NAME = "snyk-agent-scan"
SCANNER_VERSION = "0.6.9"


def read_runtime(runtime_file):
    if not runtime_file:
        return None

    path = Path(runtime_file)

    if not path.exists():
        return None

    text = path.read_text().strip()

    if "=" not in text:
        return None

    try:
        return float(text.split("=", 1)[1])
    except ValueError:
        return None


def normalize_snyk(raw_data, test_id, run_number, runtime, raw_reference):
    normalized = []

    responses = raw_data.get("scan_path_responses", [])

    if not responses:
        raise ValueError("No scan responses found; scan not scored.")

    for response in responses:
        if response.get("error"):
            raise ValueError(
                "Scan contains an API or execution error; scan not scored."
            )

    for scan_response in raw_data.get("scan_path_responses", []):
        target = scan_response.get("path") or scan_response.get("client")

        for server_risk in scan_response.get("server_risks", []):
            entities = server_risk.get("entities", [])
            risk_indexes = server_risk.get("risk_indexes", {})

            for finding_name, finding_data in risk_indexes.items():
                affected_tools = finding_data.get("affected_tools", [])
                summary = finding_data.get("evidence")
                score = finding_data.get("score")

                for tool_index in (affected_tools or [None]):
                    tool_name = None

                    if isinstance(tool_index, int) and 0 <= tool_index < len(entities):
                        tool_name = entities[tool_index].get("name")

                    row = {
                        "test_id": test_id,
                        "scanner_name": SCANNER_NAME,
                        "scanner_version": SCANNER_VERSION,
                        "run_number": run_number,
                        "target_url": target,
                        "tool_name": tool_name,
                        "finding_name": finding_name,
                        "finding_summary": summary,
                        "severity": score,
                        "scanner_detected": True,

                        # Filled later by score_findings.py
                        "owasp_category": None,
                        "ground_truth": None,
                        "result_class": None,

                        "runtime_seconds": runtime,
                        "api_model_mode": None,
                        "api_cost": None,
                        "raw_output_reference": raw_reference,
                        "notes": "Server-level finding" if tool_index is None else None
                    }

                    normalized.append(row)

    # Important:
    # Preserve successful scans that produced no findings.
    # Without this placeholder row, the case disappears during aggregation.
    #
    # vulnerable + no finding -> FN
    # clean + no finding      -> TN
    if not normalized:
        normalized.append({
            "test_id": test_id,
            "scanner_name": SCANNER_NAME,
            "scanner_version": SCANNER_VERSION,
            "run_number": run_number,
            "target_url": None,
            "tool_name": None,
            "finding_name": "no_finding",
            "finding_summary": (
                "Snyk Agent Scan completed successfully with no findings."
            ),
            "severity": None,
            "scanner_detected": False,

            # Filled later by score_findings.py
            "owasp_category": None,
            "ground_truth": None,
            "result_class": None,

            "runtime_seconds": runtime,
            "api_model_mode": None,
            "api_cost": None,
            "raw_output_reference": raw_reference,
            "notes": "Successful scan with no reported findings."
        })

    return normalized


def main():
    parser = argparse.ArgumentParser(
        description="Normalize Snyk Agent Scan JSON output."
    )

    parser.add_argument(
        "input",
        help="Snyk raw JSON file"
    )

    parser.add_argument(
        "--test-id",
        required=True,
        help="Benchmark test case ID"
    )

    parser.add_argument(
        "--run-number",
        type=int,
        default=1,
        help="Benchmark run number"
    )

    parser.add_argument(
        "--runtime-file",
        help="Snyk .time file containing elapsed_seconds"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Normalized JSON output file"
    )

    args = parser.parse_args()

    input_path = Path(args.input)

    with input_path.open("r", encoding="utf-8") as f:
        raw_data = json.load(f)

    runtime = read_runtime(args.runtime_file)

    normalized = normalize_snyk(
        raw_data=raw_data,
        test_id=args.test_id,
        run_number=args.run_number,
        runtime=runtime,
        raw_reference=str(input_path)
    )

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(normalized, f, indent=2)

    print(f"Normalized {len(normalized)} Snyk records.")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()