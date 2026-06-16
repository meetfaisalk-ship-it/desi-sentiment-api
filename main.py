from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Desi E-commerce Sentiment Analyzer API")

class ReviewInput(BaseModel):
    review_text: str

# Local Hinglish Dictionary badha di hai
positive_words = ["mast", "awesome", "good", "paisa wasool", "sahi", "best", "achha", "love", "maza", "gazab", "badiya", "superb"]
negative_words = ["bakwas", "bekar", "kharab", "waste", "fraud", "ghatiya", "late", "bad", "bekaar", "worse", "fake", "bekar"]

@app.post("/analyze-sentiment")
def analyze_review(data: ReviewInput):
    text = data.review_text.lower()
    
    pos_score = sum(1 for word in positive_words if word in text)
    neg_score = sum(1 for word in negative_words if word in text)
    
    if pos_score > neg_score:
        sentiment = "Positive (Customer Khush Hai! 😍)"
    elif neg_score > pos_score:
        sentiment = "Negative (Customer Naraz Hai! 😡)"
    else:
        sentiment = "Neutral (Normal Review 😐)"
        
    return {
        "original_review": data.review_text,
        "sentiment": sentiment,
        "status": "Success"
    }
