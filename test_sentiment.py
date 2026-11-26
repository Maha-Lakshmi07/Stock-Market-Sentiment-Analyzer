
from models.sentiment_model import analyze_sentiment

news = "TCS reports record profits and strong revenue growth."

result = analyze_sentiment(news)

print("News:", news)
print("Sentiment:", result["sentiment"])
print("Confidence:", result["confidence"], "%")
