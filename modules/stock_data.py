
import yfinance as yf


def fetch_stock_data(symbol="TCS.NS", period="1mo"):

    try:
        stock = yf.Ticker(symbol)

        data = stock.history(period=period)

        if data.empty:
            return None

        return data

    except Exception as e:
        print("Error fetching stock data:", e)
        return None
