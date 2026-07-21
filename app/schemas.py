from pydantic import BaseModel, Field


class PostInput(BaseModel):
    text: str = Field(..., min_length=1, description="The post text to analyze")


class SentimentOutput(BaseModel):
    label: str
    confidence: float
    is_confident: bool