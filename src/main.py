"""SupportOps Copilot — entry point.

Parses a support ticket CSV export, normalizes and categorizes the data,
computes summary statistics, and writes a markdown report plus CSV outputs.

Usage:
    python src/main.py sample_data/tickets_sample.csv --output-dir output
"""
import argparse
from loader import load_tickets
from normalize import normalize_tickets
from categorize import categorize_tickets
from summarize import build_summary
from report import write_outputs


def main() -> None:
    # Set up CLI arguments so this tool is easy to use from any shell
    parser = argparse.ArgumentParser(
        description="SupportOps Copilot — turn ticket exports into actionable summaries"
    )
    parser.add_argument(
        "input_csv",
        help="Path to the support ticket CSV export"
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory for generated report files (default: output)"
    )
    args = parser.parse_args()

    # Step 1: Load raw rows from the CSV file
    df = load_tickets(args.input_csv)

    # Step 2: Normalize column names, strip whitespace, parse dates
    df = normalize_tickets(df)

    # Step 3: Apply keyword-based category rules to each ticket
    df = categorize_tickets(df)

    # Step 4: Compute summary statistics (counts, average age)
    summary = build_summary(df)

    # Step 5: Write all outputs to the output directory
    write_outputs(df, summary, args.output_dir)

    print("SupportOps Copilot run complete.")


if __name__ == "__main__":
    main()
