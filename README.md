# MCP Scanner Benchmark

A reproducible benchmark for measuring MCP security scanner coverage against the OWASP MCP Top 10.

## Project Overview

The Model Context Protocol (MCP) allows AI applications to interact with external tools, data, and services. As MCP adoption grows, security scanners are being developed to identify vulnerabilities and security risks in MCP servers.

This project evaluates how accurately existing MCP security scanners detect known risks in MCP servers.

We are **not developing a new security scanner**. Instead, we are building a controlled and reproducible benchmark that allows different scanners to be tested against the same set of known vulnerable and clean MCP test cases.

## Research Question

> How accurately do current MCP security scanners detect the risks in the OWASP MCP Top 10?

## Benchmark Approach

The benchmark follows this process:

1. Build a corpus of known vulnerable and clean MCP test cases.
2. Label each test case with its corresponding OWASP MCP Top 10 category.
3. Run multiple MCP security scanners against the test cases.
4. Normalize scanner findings into a common CSV/JSON format.
5. Compare scanner findings against the ground-truth labels.
6. Calculate precision, recall, F1 score, false positives, and variance.

```text
Known MCP Test Cases
        |
        v
+---------------------+
| Vulnerable + Clean  |
| Test Cases           |
+---------------------+
        |
        v
+---------------------+
| 6+ Security Scanners|
+---------------------+
        |
        v
+---------------------+
| Normalize Findings  |
| CSV / JSON Schema   |
+---------------------+
        |
        v
+---------------------+
| Compare to Ground   |
| Truth Labels        |
+---------------------+
        |
        v
Precision / Recall / F1
False Positives / Variance
