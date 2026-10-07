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
| Test Cases          |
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

```

Project Scope
The benchmark is planned to include:
- 50+ labeled test cases
- 8+ OWASP MCP Top 10 categories
- 6+ MCP security scanners
- 10+ CVE-affected software versions
- 10+ clean control cases
- Repeated runs of LLM-based scanners to measure variation
The project will evaluate existing scanners rather than develop a new scanner.
Ground Truth
Each benchmark test case will have a known security state and will be labeled according to the applicable OWASP MCP Top 10 category.
Ground-truth labels will be used as the reference when evaluating scanner findings.
Two students will independently label cases, with disagreements reviewed and resolved with the project mentor.
Agreement will be measured using Cohen's kappa.
Metrics
Precision
The proportion of scanner findings that are actually valid vulnerabilities.
Recall
The proportion of known vulnerabilities that the scanner successfully detects.
F1 Score
A combined measure of precision and recall.
False Positives
Cases where a scanner reports a vulnerability that is not actually present.
Variance
Variation in results across repeated runs, particularly for LLM-based scanners.
Infrastructure
The benchmark will use an isolated testing environment for vulnerable MCP servers.
The infrastructure will include:
- Virtual machines and/or containers
- Vulnerable MCP test environments
- Clean control environments
- CVE-affected software versions
- Network isolation
- Fake/non-production secrets
Vulnerable environments will not contain real credentials or sensitive data.
Repository Structure
```text
mcp-scanner-benchmark/
│
├── configs/
│   └── Configuration files
│
├── docs/
│   └── Project documentation
│
├── infrastructure/
│   └── Lab and deployment infrastructure
│
├── results/
│   └── Normalized benchmark results
│
├── scanners/
│   └── Scanner configurations and documentation
│
├── scripts/
│   └── Automation and data-processing scripts
│
├── test-cases/
│   └── Vulnerable and clean benchmark cases
│
├── .gitignore
└── README.md
```

Team
Team Member	Primary Responsibility
Guy	Lab and infrastructure
Mohamed	Scanner execution, output parsing, cost logging
Ellysa	Labeling schema, OWASP mapping, agreement statistics


All team members participate in dual labeling, report writing, presentation, and final repository cleanup.
Project Milestones
End of October
- Scope approved
- OWASP version frozen
- Isolated lab operational
- DVMCP/Appsecco environments online
- 25+ test cases
- Labeling schema finalized
- Begin CVE version pinning and scanner setup
End of November
- 50+ labeled test cases
- 10+ CVE-affected versions
- 10+ clean controls
- All scanners producing output
- Full benchmark runs
- Normalized results
- Begin scoring
December / Final
- Final precision, recall, and F1 results
- Variance analysis
- False-positive analysis
- Reproducible public GitHub repository
- Final report and presentation
- Contribution to the OWASP MCP Top 10 project
Security
This repository is intended for cybersecurity research and benchmark development.
Vulnerable MCP servers are used for controlled testing only and should be operated in isolated environments.
Do not commit API keys, passwords, tokens, real credentials, or other sensitive information to this repository.
