import os
from modules.news_collector import fetch_news
from models.sentiment_model import analyze_sentiment
import pandas as pd

# Collect financial news
articles = fetch_news("Indian IT stocks TCS Infosys Wipro", 10)

results = []

print("\nAUTOMATIC NEWS SENTIMENT ANALYSIS")
print("=" * 50)

for article in articles:

    title = article["title"]

    # Analyze news headline using FinBERT
    sentiment_result = analyze_sentiment(title)

    results.append({
        "Company/News": title,
        "Source": article["source"],
        "Sentiment": sentiment_result["sentiment"],
        "Confidence": sentiment_result["confidence"],
        "Published": article["published"],
        "Link": article["link"]
    })


# Display results
df = pd.DataFrame(results)

if not df.empty:
    print(df[["Company/News", "Sentiment", "Confidence"]].to_string(index=False))

    os.makedirs("data", exist_ok=True)

    df.to_csv("data/analyzed_news.csv", index=False)

    print("\nResults saved to data/analyzed_news.csv")

else:
    print("No news articles found.")

