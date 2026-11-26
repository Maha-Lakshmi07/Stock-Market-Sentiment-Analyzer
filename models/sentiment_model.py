
from transformers import pipeline

# Load the FinBERT model
sentiment_analyzer = pipeline(
    "text-classification",
    model="ProsusAI/finbert"
)

def analyze_sentiment(news):

    result = sentiment_analyzer(news)[0]

    label = result["label"]
    score = result["score"]

    return {
        "sentiment": label,
        "confidence": round(score * 100, 2)
    }
