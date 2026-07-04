# SupportOps Copilot

> Turn raw support ticket exports into categorized summaries and manager-friendly reports — in seconds, with no extra dependencies.

## What it does
SupportOps Copilot ingests a support ticket CSV export, normalizes the data, categorizes recurring issues, and generates a plain-English markdown report plus CSV summaries. No dashboards, no subscriptions, no API keys.

## Who it's for
- Support leads and IT ops managers who get periodic ticket exports
- Anyone who manually scrolls through Zendesk/Freshdesk/ServiceNow exports trying to find patterns
- Developers and IT admins who want to automate support reporting

## Problem it solves
Most support teams have ticket exports but no fast way to turn them into something readable. This tool replaces a manual spreadsheet cleanup and summary session with a single command.

## Usage
```bash
python src/main.py sample_data/tickets_sample.csv --output-dir output
```

## Input format
A CSV with these columns (additional columns are ignored):
| Column | Required |
|---|---|
| ticket_id | ✅ |
| subject | ✅ |
| description | ✅ |
| status | ✅ |
| priority | ✅ |
| created_at | ✅ |
| updated_at | ✅ |
| assignee | optional |
| group | optional |
| tags | optional |

## Outputs
| File | What it contains |
|---|---|
| `output/report.md` | Full summary report in markdown |
| `output/summary.csv` | Ticket count and average age |
| `output/category_counts.csv` | Category breakdown |

## Sample output
```
# SupportOps Copilot Report

- Ticket count: 4
- Average age (days): 2.25

## Category counts
- Login / Access: 2
- Billing / Payments: 1
- Device / Hardware: 1

## Status counts
- open: 2
- pending: 1
- solved: 1

## Recommended next actions
- Review the highest-volume category for repeat root causes.
- Inspect open and pending tickets for aging risk.
- Use these counts to guide macros, docs, or automation opportunities.
```

## Requirements
- Python 3.9+
- No external dependencies — uses standard library only

## Limitations (MVP)
- Categorization is keyword-based and may miss nuanced intent
- Trend detection is not time-series aware yet
- Date parsing supports `YYYY-MM-DD HH:MM:SS` and ISO 8601 only
- Not tested against non-UTF-8 encodings

## Project structure
```
supportops-copilot/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── sample_data/
│   └── tickets_sample.csv
├── output/
├── src/
│   ├── main.py
│   ├── loader.py
│   ├── normalize.py
│   ├── categorize.py
│   ├── summarize.py
│   └── report.py
├── tests/
│   ├── test_loader.py
│   ├── test_categorize.py
│   └── test_summary.py
└── docs/
    └── example-output.md
```

## Roadmap
- configurable category rules
- SLA aging flags
- time-series trend detection
- multi-file batch processing
- optional LLM-powered summary mode
