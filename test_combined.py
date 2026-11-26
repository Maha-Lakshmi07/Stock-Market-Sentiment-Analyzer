
from modules.combined_data import create_combined_dataset

df = create_combined_dataset(
    symbol="TCS.NS",
    query="TCS",
    period="1y",
    max_news=30
)

if df is not None:
    print("\nDataset shape:", df.shape)
    print("\nDataset columns:")
    print(df.columns.tolist())
print("\nNEWS COVERAGE ANALYSIS")

news_columns = [
    "Positive_News",
    "Negative_News",
    "Neutral_News"
]

news_days = (df[news_columns].sum(axis=1) > 0).sum()

print("Total trading days:", len(df))
print("Trading days with news:", news_days)
print("Trading days without news:", len(df) - news_days)

print("\nTotal sentiment counts:")
print(df[news_columns].sum())


print("\nDATES WITH NEWS")

news_columns = [
    "Positive_News",
    "Negative_News",
    "Neutral_News"
]

news_days_df = df[df[news_columns].sum(axis=1) > 0]

print(
    news_days_df[
        ["Date", "Positive_News", "Negative_News", "Neutral_News"]
    ].to_string(index=False)
)
