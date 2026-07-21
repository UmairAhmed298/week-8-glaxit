from textblob import TextBlob

# Below this polarity threshold, we don't trust the label enough to commit to it.
CONFIDENCE_THRESHOLD = 0.2


def predict_sentiment(text: str):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity  # -1 (negative) to 1 (positive)
    confidence = round(abs(polarity), 4)
    is_confident = confidence >= CONFIDENCE_THRESHOLD

    if not is_confident:
        label = "UNCERTAIN"
    elif polarity > 0:
        label = "POSITIVE"
    elif polarity < 0:
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"

    return {
        "label": label,
        "confidence": confidence,
        "is_confident": is_confident,
    }