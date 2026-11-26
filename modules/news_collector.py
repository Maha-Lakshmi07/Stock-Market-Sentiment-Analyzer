
import feedparser
from urllib.parse import quote
from datetime import datetime, timedelta, timezone


def fetch_news(
    query="Indian stock market",
    max_results=10,
    lookback_days=7
):

    search_query = quote(f"{query} when:{lookback_days}d")

    url = (
        "https://news.google.com/rss/search?q="
        + search_query
        + "&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(url)

    news_list = []

    cutoff_date = (
        datetime.now(timezone.utc)
        - timedelta(days=lookback_days)
    )

    for article in feed.entries:

        published_time = article.get("published_parsed")

        if not published_time:
            continue

        published_date = datetime(
            *published_time[:6],
            tzinfo=timezone.utc
        )

        if published_date < cutoff_date:
            continue

        news = {
            "title": article.get("title", "No title"),
            "link": article.get("link", ""),
            "published": article.get("published", "Unknown"),
            "published_date": published_date,
            "source": article.get("source", {}).get(
                "title", "Google News"
            )
        }

        news_list.append(news)

        if len(news_list) >= max_results:
            break

    return news_list


import requests


def fetch_gdelt_news(
    query="Tata Consultancy Services",
    max_results=20,
lookback_days=7
):
    """
    Fetch historical financial news from GDELT.
    Returns articles in the same format as fetch_news().
    """

    url = "https://api.gdeltproject.org/api/v2/doc/doc"

    params = {
        "query": query,
        "mode": "artlist",
        "format": "json",
        "maxrecords": min(max_results, 250),
        "sort": "datedesc",
        "timespan": f"{lookback_days}d"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        news_list = []

        for article in data.get("articles", []):
            news_list.append({
                "title": article.get("title", "No title"),
                "link": article.get("url", ""),
                "published": article.get("seendate", "Unknown"),
                "published_date": article.get("seendate"),
                "source": article.get("domain", "GDELT")
            })

        return news_list

    except requests.RequestException as e:
        print("GDELT news collection error:", e)
        return []

    except ValueError as e:
        print("GDELT response error:", e)
        return []

