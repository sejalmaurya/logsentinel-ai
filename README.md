# LogSentinel AI

An unsupervised security log anomaly detector with explainable deviation indicators.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## How it works

Train Isolation Forest on synthetic normal activity windows. Score monitored windows, adjust the expected alert fraction, and inspect features with the largest standardized deviations from baseline.

## Data and evaluation

The bundled CSV contains synthetic demonstration data, not personal or production data. Results on it are for illustration only.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Limitations and responsible use

Unusual activity is not automatically malicious. Baselines can drift. This project is for defensive analysis and does not access networks or execute automated responses.

## Repository structure

- `app.py`: interactive Streamlit dashboard
- `model.py`: reusable analytical engine
- `data/sample.csv`: reproducible example data
- `tests/`: automated checks
- `docs/DESIGN.md`: data schema and design notes

Built as an educational AI portfolio project. Review and understand the code before using it in a real application.
