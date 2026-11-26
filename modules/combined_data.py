
from bisect import bisect_left, bisect_right
import pandas as pd
import os

from modules.stock_data import fetch_stock_data
from modules.news_collector import fetch_news
from models.sentiment_model import analyze_sentiment


def create_combined_dataset(
    symbol="TCS.NS",
    query="TCS",
    period="1y",
    max_news=30
):

    # Step 1: Fetch stock market data
    stock_data = fetch_stock_data(symbol, period)

    print(
        "Total stock records fetched:",
        len(stock_data) if stock_data is not None else 0
    )

    if stock_data is None:
        print("Unable to fetch stock data.")
        return None

    # Prepare stock data
    stock_df = stock_data.reset_index()

    stock_df["Date"] = pd.to_datetime(
        stock_df["Date"]
    ).dt.date

    stock_dates = sorted(stock_df["Date"].tolist())

    # Step 2: Fetch financial news
    articles = fetch_news(query, max_news)

    print("Number of news articles fetched:", len(articles))

    if not articles:
        print("No news articles found.")
        return None

    # Step 3: Analyze news using FinBERT
    news_records = []

    for article in articles:

        result = analyze_sentiment(article["title"])

        # Convert publication time to Indian Standard Time
        published_time = pd.to_datetime(
            article["published"], utc=True
        ).tz_convert("Asia/Kolkata")

        published_date = published_time.date()

        # Market closing time: 3:30 PM IST
        market_close = pd.Timestamp(
            f"{published_date} 15:30",
            tz="Asia/Kolkata"
        )

        # Assign news to the correct trading date
        if (
            published_date in stock_dates
            and published_time >= market_close
        ):
            trading_index = bisect_right(
                stock_dates, published_date
            )
        else:
            trading_index = bisect_left(
                stock_dates, published_date
            )

        # Skip news outside available stock dates
        if trading_index >= len(stock_dates):
            continue

        assigned_date = stock_dates[trading_index]

        news_records.append({
            "Date": assigned_date,
            "Sentiment": result["sentiment"].lower(),
            "Confidence": result["confidence"]
        })

    # Create news DataFrame
    news_df = pd.DataFrame(news_records)

    if news_df.empty:
        print("No news could be matched to stock dates.")
        return None

    # Step 4: Group news sentiment date-wise
    sentiment_data = news_df.pivot_table(
        index="Date",
        columns="Sentiment",
        values="Confidence",
        aggfunc="count",
        fill_value=0
    )

    sentiment_data.columns = [
        f"{column.capitalize()}_News"
        for column in sentiment_data.columns
    ]

    # Step 5: Combine stock and sentiment data
    combined_df = stock_df.merge(
        sentiment_data,
        on="Date",
        how="left"
    )

    # Step 6: Fill missing sentiment counts
    sentiment_columns = [
        "Positive_News",
        "Negative_News",
        "Neutral_News"
    ]

    for column in sentiment_columns:
        if column not in combined_df.columns:
            combined_df[column] = 0

    combined_df[sentiment_columns] = (
        combined_df[sentiment_columns].fillna(0)
    )

    # Step 7: Calculate daily stock return
    combined_df["Daily_Return"] = (
        combined_df["Close"].pct_change() * 100
    )

    # Step 8: Save combined dataset
    os.makedirs("data", exist_ok=True)

    combined_df.to_csv(
        "data/combined_dataset.csv",
        index=False
    )

    print("\nCombined dataset created successfully!")
    print(combined_df.tail())

    return combined_df
