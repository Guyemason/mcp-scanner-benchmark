#!/usr/bin/env python3

import argparse
import json
from collections import defaultdict
from pathlib import Path


def safe_divide(a, b):
    return a / b if b else 0.0


def main():
    parser = argparse.ArgumentParser(
        description="Calculate scanner metrics from case-level benchmark results."
    )

    parser.add_argument(
        "input",
        help="Case-level JSON results file"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Metrics JSON output file"
    )

    args = parser.parse_args()

    with Path(args.input).open("r", encoding="utf-8") as f:
        records = json.load(f)

    counts = defaultdict(lambda: {
        "TP": 0,
        "FP": 0,
        "FN": 0,
        "TN": 0
    })

    for row in records:
        scanner = row.get("scanner_name")
        result = row.get("result_class")

        if result in {"TP", "FP", "FN", "TN"}:
            counts[scanner][result] += 1

    metrics = []

    for scanner, c in counts.items():
        tp = c["TP"]
        fp = c["FP"]
        fn = c["FN"]
        tn = c["TN"]

        precision = safe_divide(tp, tp + fp)
        recall = safe_divide(tp, tp + fn)
        f1 = safe_divide(
            2 * precision * recall,
            precision + recall
        )

        metrics.append({
            "scanner_name": scanner,
            "TP": tp,
            "FP": fp,
            "FN": fn,
            "TN": tn,
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
            "total_cases": tp + fp + fn + tn
        })

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    for row in metrics:
        print(
            f"{row['scanner_name']}: "
            f"TP={row['TP']} FP={row['FP']} "
            f"FN={row['FN']} TN={row['TN']} "
            f"Precision={row['precision']:.4f} "
            f"Recall={row['recall']:.4f} "
            f"F1={row['f1']:.4f}"
        )

    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
