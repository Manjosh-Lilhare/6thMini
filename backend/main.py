from fastapi import FastAPI
from models.schemas import (
    MessageRequest,
    MessageResponse,
    WeeklySummaryRequest,
    WeeklySummaryResponse
)
from services.emotion import detect_emotion
from services.llm import generate_reply, generate_weekly_summary
from services.crisis import check_crisis
from services.risk import calculate_risk


app = FastAPI()


@app.post("/analyze", response_model=MessageResponse)
def analyze(data: MessageRequest):

    # 🚨 Crisis Override (Highest Priority)
    if check_crisis(data.message):
        return {
            "emotion": "crisis",
            "risk": "high",
            "risk_score": 100,
            "reply": "You matter more than you know. Please reach out to someone you trust or local emergency support immediately. ❤️"
        }

    # 🧠 Emotion Detection
    emotion, confidence = detect_emotion(data.message)

    # 📊 Risk Calculation
    risk_level, risk_score = calculate_risk(emotion, confidence)

    # 🤖 AI Response
    reply = generate_reply(data.message, emotion)

    return {
        "emotion": emotion,
        "risk": risk_level,
        "risk_score": risk_score,
        "reply": reply
    }


@app.post("/weekly-summary", response_model=WeeklySummaryResponse)
def weekly_summary(data: WeeklySummaryRequest):

    if not data.entries:
        return {"summary": "No entries available for summary."}

    combined_text = "\n".join(data.entries)

    try:
        summary = generate_weekly_summary(combined_text)
        return {"summary": summary}
    except Exception:
        return {"summary": "Unable to generate summary right now."}