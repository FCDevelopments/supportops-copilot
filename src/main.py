import argparse
from loader import load_tickets
from normalize import normalize_tickets
from categorize import categorize_tickets
from summarize import build_summary
from report import write_outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="SupportOps Copilot")
    parser.add_argument("input_csv", help="Path to the support ticket CSV export")
    parser.add_argument("--output-dir", default="output", help="Directory for generated files")
    args = parser.parse_args()

    df = load_tickets(args.input_csv)
    df = normalize_tickets(df)
    df = categorize_tickets(df)
    summary = build_summary(df)
    write_outputs(df, summary, args.output_dir)

    print("SupportOps Copilot run complete.")


if __name__ == "__main__":
    main()
