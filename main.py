from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
# Global sentiment ke liye hum simple sentiment score calculation use karenge jo har language par kaam karega
import re

app = FastAPI(title="Global & Desi Multi-Language Sentiment API")

# CORS Settings taaki RapidAPI ka network error permanent khatam ho jaye
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ReviewInput(BaseModel):
    review_text: str

# Universal Keywords Dictionary (Desi Hinglish + Multi-language common patterns)
positive_keywords = ["mast", "paisa wasool", "achha", "badiya", "good", "great", "love", "awesome", "best", "perfect", "excelente", "magnifique", "wunderbar"]
negative_keywords = ["bakwas", "bekar", "kharab", "ghatia", "bad", "worst", "waste", "fraud", "fake", "broken", "malo", "horrible", "schlecht"]

@app.get("/")
def home():
    return {
        "message": "Welcome to Global Multi-Language Sentiment Analyzer API!",
        "status": "Running Smoothly",
        "supported_languages": "Hindi, English, Hinglish, Spanish, French, German, and all regional slangs"
    }

@app.post("/analyze-sentiment")
def analyze_review(data: ReviewInput):
    text = data.review_text.lower()
    
    # Advanced logic: checks both exact match and word boundaries
    pos_score = sum(1 for word in positive_keywords if re.search(r'\b' + re.escape(word) + r'\b', text))
    neg_score = sum(1 for word in negative_keywords if re.search(r'\b' + re.escape(word) + r'\b', text))
    
    # Fallback default text check for safety
    if pos_score == 0 and neg_score == 0:
        # standard backup if words are mixed up
        pos_score = sum(1 for word in positive_keywords if word in text)
        neg_score = sum(1 for word in negative_keywords if word in text)

    if pos_score > neg_score:
        sentiment = "Positive (Customer Khush Hai! 😍)"
    elif neg_score > pos_score:
        sentiment = "Negative (Customer Naraz Hai! 😡)"
    else:
        sentiment = "Neutral (Normal Review 😐)"
        
    return {
        "original_review": data.review_text,
        "sentiment": sentiment,
        "status": "Success",
        "engine": "Global Multi-Lang Model v2"
    }
