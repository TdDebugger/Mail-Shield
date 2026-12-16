# Mail Shield

A lightweight Python email spam and phishing analyzer that flags suspicious messages and explains *why* they look risky.

## Roadmap
- [x] Rule-based phishing keyword scanner (`scanner.py`)
- [ ] ML spam classifier (TF-IDF + Naive Bayes)
- [x] Suspicious URL & urgency-pattern explainer
- [ ] Streamlit web app demo

## Usage
```bash
python scanner.py
```

# Mail-Shield — ML Phishing & Spam Scoring API

Real-time email classification microservice combining a trained **TF-IDF + Multinomial Naive Bayes** model with URL heuristic checks (shortened links, raw IP URLs, and `@` redirects) to output a 0–100 risk score.

## Tech Stack
- **Backend & ML:** Python, FastAPI, Scikit-Learn, Joblib, Pydantic
- **Testing & Ops:** Pytest, Docker

## Quickstart
```bash
pip install -r requirements.txt
python train.py
uvicorn api:app --reload
```
Open `http://127.0.0.1:8000/docs` to test `POST /predict` interactively, or run `pytest` to execute the test suite.
