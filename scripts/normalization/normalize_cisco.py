#!/usr/bin/env python3

import argparse
import json
from pathlib import Path


SCANNER_NAME = "cisco-mcp-scanner"
SCANNER_VERSION = "4.8.5"


def read_runtime(runtime_file):
    """Read elapsed_seconds=X from the .time file."""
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


def normalize_cisco(raw_data, test_id, run_number, runtime, raw_reference):
    normalized = []

    target_url = raw_data.get("server_url")

    for result in raw_data.get("scan_results", []):
        tool_name = result.get("tool_name")

        yara = result.get("findings", {}).get("yara_analyzer", {})

        severity = yara.get("severity")
        summary = yara.get("threat_summary")
        threat_names = yara.get("threat_names", [])
        total_findings = yara.get("total_findings", 0)

        scanner_detected = total_findings > 0 or not result.get("is_safe", True)

        finding_name = None

        if (
            threat_names == ["PROMPT INJECTION"]
            and "coercive injection" in (summary or "").lower()
            and total_findings == 1
        ):
            finding_name = "coercive_injection"
        elif threat_names:
            finding_name = ", ".join(threat_names)
        elif scanner_detected:
            finding_name = "yara_finding"
        else:
            finding_name = "no_threat_detected"

        row = {
            "test_id": test_id,
            "scanner_name": SCANNER_NAME,
            "scanner_version": SCANNER_VERSION,
            "run_number": run_number,
            "target_url": target_url,
            "tool_name": tool_name,
            "finding_name": finding_name,
            "finding_summary": summary,
            "severity": severity,
            "scanner_detected": scanner_detected,

            # Filled later using the benchmark ground truth
            "owasp_category": None,
            "ground_truth": None,
            "result_class": None,

            "runtime_seconds": runtime,
            "api_model_mode": None,
            "api_cost": 0,
            "raw_output_reference": raw_reference,
            "notes": None
        }

        normalized.append(row)

    return normalized


def main():
    parser = argparse.ArgumentParser(
        description="Normalize Cisco MCP Scanner JSON output."
    )

    parser.add_argument("input", help="Cisco raw JSON file")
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
        help="Cisco .time file containing elapsed_seconds"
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

    normalized = normalize_cisco(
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

    print(f"Normalized {len(normalized)} Cisco records.")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
