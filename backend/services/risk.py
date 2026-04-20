def calculate_risk(emotion: str, confidence: float):

    # Base risk mapping
    emotion_risk_map = {
        "joy": 10,
        "neutral": 20,
        "surprise": 25,
        "fear": 60,
        "anger": 65,
        "sadness": 75,
        "disgust": 70
    }

    base = emotion_risk_map.get(emotion.lower(), 30)

    # Adjust by confidence
    adjusted = base + (confidence * 20)

    # Cap between 0 and 100
    score = min(100, max(0, int(adjusted)))

    if score >= 75:
        level = "high"
    elif score >= 45:
        level = "medium"
    else:
        level = "low"

    return level, score