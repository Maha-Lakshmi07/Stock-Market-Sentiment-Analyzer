
import yfinance as yf

# TCS stock symbol on NSE
stock = yf.Ticker("TCS.NS")

# Fetch the last 1 month of stock data
data = stock.history(period="1y")

print("TCS Stock Market Data")
print(data.tail())
print("\nTotal trading records:", len(data))

if not data.empty:
    print("\nLatest Closing Price:")
    print(data["Close"].iloc[-1])

    print("\nStock data fetched successfully!")
else:
    print("No stock data available.")
