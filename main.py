import argparse
import pandas as pd
from src.rules import tag_email
from src.utils import ensure_columns, parse_dates, stats_summary

def run(input_path: str, out_path: str) -> None:
    df = pd.read_csv(input_path)
    ensure_columns(df)
    df = parse_dates(df)
    tags = df.apply(lambda r: tag_email(r.get("subject", ""), r.get("body", "")), axis=1)
    df["category"] = [t[0] for t in tags]
    df["priority"] = [t[1] for t in tags]
    df.to_csv(out_path, index=False)
    summary = stats_summary(df)
    print("=== Summary ===")
    for k, v in summary.items():
        print(f"{k}: {v}")
    print(f"\nSaved tagged data -> {out_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Support Email Analyzer (rule-based)")
    parser.add_argument("--input", required=True, help="Path to input CSV (sender, subject, body, sent_date)")
    parser.add_argument("--out", required=True, help="Path to save tagged CSV")
    args = parser.parse_args()
    run(args.input, args.out)
