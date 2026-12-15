import os
import re
import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Mail-Shield Scoring API",
    description="Real-time ML + heuristic phishing and spam detection microservice.",
    version="1.0.0",
)

MODEL_PATH = os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "model.joblib")
model = joblib.load(MODEL_PATH)

SHORTENERS = ("bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly")


class EmailRequest(BaseModel):
    text: str = Field(..., min_length=3,
                      description="Raw email subject and body text")


class PredictionResponse(BaseModel):
    label: str
    risk_score: int
    ml_spam_probability: float
    flags: list[str]


def extract_url_flags(text: str) -> list[str]:
    flags = []
    urls = re.findall(r"https?://\S+", text)
    for url in urls:
        if any(short in url.lower() for short in SHORTENERS):
            flags.append(f"Shortened URL detected: {url}")
        if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
            flags.append(f"Raw IP address link: {url}")
        if "@" in url:
            flags.append(f"Suspicious '@' redirect in URL: {url}")
    return flags


@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": model is not None}


@app.post("/predict", response_model=PredictionResponse)
def predict_email(payload: EmailRequest):
    cleaned = payload.text.strip()
    if not cleaned:
        raise HTTPException(
            status_code=400, detail="Email text cannot be empty.")

    spam_prob = float(model.predict_proba([cleaned])[0][1])
    url_flags = extract_url_flags(cleaned)

    # Combine ML probability (up to 80 pts) + URL heuristics (up to 20 pts)
    url_boost = min(len(url_flags) * 20, 20)
    risk_score = min(int(round(spam_prob * 80)) + url_boost, 100)
    label = "Spam/Phishing" if risk_score >= 50 else "Safe"

    if spam_prob >= 0.65:
        url_flags.insert(
            0, f"High ML spam confidence ({round(spam_prob * 100, 1)}%)")

    return PredictionResponse(
        label=label,
        risk_score=risk_score,
        ml_spam_probability=round(spam_prob, 4),
        flags=url_flags,
    )
