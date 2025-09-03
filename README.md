# Support Email Analyzer

Rule-based categorization and prioritization for customer support emails.  
**One-command run** to tag emails by category and urgency, and generate quick insights.

## Features
- Tags emails into categories: Login/Access, Password Reset, Billing, Pricing, Integration/API, Subscription/General, Account Verification, Other
- Flags priority (High/Normal) using urgency keywords
- Produces a `outputs/tagged_emails.csv` and a console summary
- Zero training needed, fast and explainable

## Quickstart
```bash
# 1) Create & activate a venv (optional)
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run on the sample data
python main.py --input data/sample_support_emails.csv --out outputs/tagged_emails.csv

# 4) (Optional) Run tests
pytest -q
```

## CLI Usage
```bash
python main.py --input <path_to_csv> --out <output_csv>
```
- Input CSV must have columns: `sender, subject, body, sent_date`.

## GitHub Repo Description (<= 500 chars)
Support Email Analyzer: rule-based NLP to auto-tag support emails by category (login, password, billing, pricing, integration, subscription, verification) and priority (High/Normal). One command to process CSVs and export tagged results + quick stats. No training needed; explainable keyword rules. Includes tests and sample dataset.

## Files
- `main.py` — entry point CLI
- `src/rules.py` — keyword rules & tagging logic
- `src/utils.py` — helpers (cleaning, datetime handling, stats)
- `data/sample_support_emails.csv` — provided sample data
- `outputs/` — generated results
- `tests/test_rules.py` — basic unit tests

## License
MIT
