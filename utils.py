import pandas as pd
from datetime import datetime

REQUIRED_COLS = ["sender", "subject", "body", "sent_date"]

def ensure_columns(df: pd.DataFrame) -> None:
    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

def parse_dates(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["sent_date"] = pd.to_datetime(df["sent_date"], errors="coerce")
    return df

def stats_summary(df: pd.DataFrame) -> dict:
    by_cat = df["category"].value_counts().to_dict()
    by_priority = df["priority"].value_counts().to_dict()
    by_day = df.assign(day=df["sent_date"].dt.date)["day"].value_counts().sort_index().astype(int).to_dict()
    top_senders = df["sender"].value_counts().head(5).to_dict()
    return {
        "by_category": by_cat,
        "by_priority": by_priority,
        "by_day": by_day,
        "top_senders": top_senders,
    }
