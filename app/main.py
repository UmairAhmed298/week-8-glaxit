from fastapi import FastAPI, HTTPException

from app.schemas import PostInput, SentimentOutput
from app.model import predict_sentiment

app = FastAPI(title="Sentiment Analysis API")


@app.get("/")
def root():
    return {"message": "Sentiment Analysis API is running"}


@app.post("/predict", response_model=SentimentOutput)
def predict(post: PostInput):
    if not post.text.strip():
        raise HTTPException(status_code=400, detail="Text field cannot be empty")

    result = predict_sentiment(post.text)
    return result