
from modules.news_collector import fetch_news

# Fetch financial news
news_articles = fetch_news("TCS Infosys Indian stock market")

print("Number of articles fetched:", len(news_articles))

print("\nSTOCK MARKET NEWS")
print("--------------------------")

for article in news_articles:
    print("\nTitle:", article["title"])
    print("Source:", article["source"])
    print("Published:", article["published"])
    print("Link:", article["link"])
    print("--------------------------")



