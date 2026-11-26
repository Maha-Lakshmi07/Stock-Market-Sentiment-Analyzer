
import os
import joblib
import streamlit as st
import pandas as pd

from models.sentiment_model import analyze_sentiment
from modules.news_collector import fetch_news
from modules.stock_data import fetch_stock_data


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Stock Market Sentiment Analyzer",
    page_icon="📈",
    layout="wide"
)


# --------------------------------------------------
# 2. LOAD TRAINED MACHINE LEARNING MODEL
# --------------------------------------------------

MODEL_PATH = "models/stock_prediction_model.pkl"


@st.cache_resource
def load_prediction_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None


prediction_model = load_prediction_model()


# --------------------------------------------------
# 3. SESSION STATE INITIALIZATION
# --------------------------------------------------

if "stock_data" not in st.session_state:
    st.session_state["stock_data"] = None

if "stock_company" not in st.session_state:
    st.session_state["stock_company"] = None

if "news_results" not in st.session_state:
    st.session_state["news_results"] = None


# --------------------------------------------------
# 4. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("📈 Navigation")

page = st.sidebar.radio(
    "Choose a Page",
    [
        "Home",
        "News Analysis",
        "Stock Prediction",
        "About"
    ]
)


# --------------------------------------------------
# 5. HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.title("📈 Stock Market News Sentiment Analyzer")

    st.write(
        """
        Analyze financial news sentiment and explore stock market
        trends using FinBERT and Machine Learning.
        """
    )

    st.subheader("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Technology", "FinBERT")
    col2.metric("ML Algorithm", "Random Forest")
    col3.metric("Data Source", "Yahoo Finance")

    st.subheader("Key Features")

    st.markdown(
        """
        - 📰 Collect financial news headlines.
        - 🤖 Analyze news using FinBERT.
        - 📊 Visualize positive, negative and neutral sentiment.
        - 📈 Retrieve historical stock market data.
        - 🔮 Predict the next trading day's direction (UP/DOWN)
          using a trained Random Forest model.
        """
    )

    st.info(
        "This project is an educational prototype. "
        "Its predictions are experimental and should not be "
        "used as financial advice."
    )


# --------------------------------------------------
# 6. NEWS ANALYSIS PAGE
# --------------------------------------------------

elif page == "News Analysis":

    st.title("📰 Financial News Sentiment Analysis")

    st.write(
        "Collect recent financial headlines and analyze "
        "their sentiment using FinBERT."
    )

    query = st.selectbox(
        "Select a Company or Topic",
        [
            "Indian stock market",
            "TCS",
            "Infosys",
            "Wipro",
            "Reliance",
            "HDFC Bank",
            "ICICI Bank",
            "NIFTY IT"
        ]
    )

    max_articles = st.slider(
        "Number of News Articles",
        min_value=5,
        max_value=20,
        value=10
    )

    if st.button("Analyze News"):

        with st.spinner("Collecting news and analyzing sentiment..."):

            articles = fetch_news(query, max_articles)

            results = []

            for article in articles:

                sentiment_result = analyze_sentiment(
                    article["title"]
                )

                results.append({
                    "Title": article["title"],
                    "Source": article["source"],
                    "Published": article["published"],
                    "Sentiment": sentiment_result["sentiment"],
                    "Confidence": sentiment_result["confidence"],
                    "Link": article["link"]
                })

            st.session_state["news_results"] = results

    # Display results after analysis

    results = st.session_state["news_results"]

    if results is not None:

        if len(results) == 0:

            st.warning("No news articles found.")

        else:

            df = pd.DataFrame(results)

            st.subheader("Sentiment Summary")

            sentiment_counts = (
                df["Sentiment"]
                .value_counts()
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Positive",
                int(sentiment_counts.get("positive", 0))
            )

            col2.metric(
                "Negative",
                int(sentiment_counts.get("negative", 0))
            )

            col3.metric(
                "Neutral",
                int(sentiment_counts.get("neutral", 0))
            )

            st.subheader("Sentiment Distribution")

            st.bar_chart(sentiment_counts)

            st.subheader("Analyzed News Headlines")

            st.dataframe(
                df.drop(columns=["Link"]),
                use_container_width=True
            )

            st.subheader("News Article Links")

            for article in results:

                st.markdown(
                    f"- [{article['Title']}]({article['Link']})"
                )

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download News Analysis CSV",
                data=csv,
                file_name="analyzed_news.csv",
                mime="text/csv"
            )

            st.caption(
                "Confidence represents FinBERT's confidence in "
                "the sentiment classification, not the probability "
                "of a stock price increasing or decreasing."
            )


# --------------------------------------------------
# 7. STOCK PREDICTION PAGE
# --------------------------------------------------

elif page == "Stock Prediction":

    st.title("📊 Stock Data and Price Direction Prediction")

    st.write(
        "Fetch historical stock data and predict the next "
        "trading day's direction."
    )

    company_symbols = {
        "TCS": "TCS.NS",
        "Infosys": "INFY.NS",
        "Wipro": "WIPRO.NS",
        "Reliance": "RELIANCE.NS",
        "HDFC Bank": "HDFCBANK.NS"
    }

    company = st.selectbox(
        "Select Company",
        list(company_symbols.keys())
    )

    symbol = company_symbols[company]

    period = st.selectbox(
        "Select Historical Period",
        ["1mo", "3mo", "6mo", "1y"]
    )

    # Fetch stock data

    if st.button("Fetch Stock Data"):

        with st.spinner("Fetching stock market data..."):

            fetched_data = fetch_stock_data(
                symbol,
                period
            )

            if fetched_data is None or fetched_data.empty:

                st.error("Unable to fetch stock data.")

                st.session_state["stock_data"] = None
                st.session_state["stock_company"] = None

            else:

                st.session_state["stock_data"] = fetched_data
                st.session_state["stock_company"] = company

                st.success("Stock data fetched successfully!")

    # Display fetched data

    stock_data = st.session_state["stock_data"]

    if (
        stock_data is not None
        and st.session_state["stock_company"] == company
    ):

        st.subheader(f"{company} Historical Stock Data")

        latest = stock_data.iloc[-1]

        previous_close = (
            stock_data["Close"].iloc[-2]
            if len(stock_data) >= 2
            else latest["Close"]
        )

        price_change = (
            (latest["Close"] - previous_close)
            / previous_close
        ) * 100 if previous_close != 0 else 0

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Latest Closing Price",
            f"₹{latest['Close']:.2f}"
        )

        col2.metric(
            "Daily Change",
            f"{price_change:.2f}%"
        )

        col3.metric(
            "Trading Volume",
            f"{int(latest['Volume']):,}"
        )

        st.subheader("Stock Price Trend")

        st.line_chart(stock_data["Close"])

        st.subheader("Historical Stock Records")

        st.dataframe(
            stock_data,
            use_container_width=True
        )

        # ------------------------------------------
        # MACHINE LEARNING PREDICTION
        # ------------------------------------------

        st.divider()

        st.subheader("🤖 Machine Learning Prediction")

        if company != "TCS":

            st.warning(
                "The current trained model uses TCS historical "
                "data. Select TCS to use the prediction model."
            )

        elif prediction_model is None:

            st.error(
                "Trained model not found. Run train_model.py first."
            )

        elif len(stock_data) < 2:

            st.warning(
                "At least two stock records are required."
            )

        else:

            st.write(
                "The Random Forest model uses stock indicators "
                "and recent news sentiment to estimate the next "
                "trading day's direction."
            )

            if st.button("Predict Next Trading Day"):

                with st.spinner(
                    "Analyzing recent news and generating prediction..."
                ):

                    try:

                        # Calculate latest daily return

                        daily_return = (
                            stock_data["Close"].pct_change().iloc[-1]
                            * 100
                        )

                        # Fetch recent TCS news

                        articles = fetch_news(
                            "TCS",
                            max_results=10
                        )

                        positive_news = 0
                        negative_news = 0
                        neutral_news = 0

                        # Analyze news using FinBERT

                        for article in articles:

                            result = analyze_sentiment(
                                article["title"]
                            )

                            sentiment = result["sentiment"].lower()

                            if sentiment == "positive":
                                positive_news += 1

                            elif sentiment == "negative":
                                negative_news += 1

                            else:
                                neutral_news += 1

                        # Create prediction input

                        prediction_input = pd.DataFrame([{
                            "Open": float(stock_data["Open"].iloc[-1]),
                            "High": float(stock_data["High"].iloc[-1]),
                            "Low": float(stock_data["Low"].iloc[-1]),
                            "Close": float(stock_data["Close"].iloc[-1]),
                            "Volume": float(stock_data["Volume"].iloc[-1]),
                            "Dividends": float(
                                stock_data["Dividends"].iloc[-1]
                            ),
                            "Stock Splits": float(
                                stock_data["Stock Splits"].iloc[-1]
                            ),
                            "Daily_Return": float(daily_return),
                            "Negative_News": negative_news,
                            "Neutral_News": neutral_news,
                            "Positive_News": positive_news
                        }])

                        # Match training feature order

                        feature_order = (
                            prediction_model.feature_names_in_
                        )

                        prediction_input = prediction_input[
                            list(feature_order)
                        ]

                        # Generate prediction

                        prediction = prediction_model.predict(
                            prediction_input
                        )[0]

                        probabilities = (
                            prediction_model.predict_proba(
                                prediction_input
                            )[0]
                        )

                        class_labels = list(
                            prediction_model.classes_
                        )

                        predicted_index = class_labels.index(
                            prediction
                        )

                        model_confidence = (
                            probabilities[predicted_index] * 100
                        )

                        # Display result

                        st.subheader("Prediction Result")

                        if prediction == 1:

                            st.success(
                                "Predicted Direction: UP 📈"
                            )

                        else:

                            st.error(
                                "Predicted Direction: DOWN 📉"
                            )

                        st.metric(
                            "Model Confidence",
                            f"{model_confidence:.2f}%"
                        )

                        st.subheader("News Sentiment Used")

                        col1, col2, col3 = st.columns(3)

                        col1.metric(
                            "Positive News",
                            positive_news
                        )

                        col2.metric(
                            "Negative News",
                            negative_news
                        )

                        col3.metric(
                            "Neutral News",
                            neutral_news
                        )

                        st.write(
                            "Total recent articles analyzed:",
                            len(articles)
                        )

                        st.warning(
                            "This is an experimental prediction, "
                            "not a reliable forecast or financial advice. "
                            "The model was trained on limited historical "
                            "news coverage, and the recent news features "
                            "used here may not match the historical "
                            "training features exactly."
                        )

                    except Exception as e:

                        st.error(
                            f"Prediction error: {e}"
                        )


# --------------------------------------------------
# 8. ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.title("ℹ️ About the Project")

    st.write(
        """
        **Stock Market News Sentiment Analyzer**

        This project combines financial news sentiment analysis
        with historical stock market data to explore stock price
        direction prediction.
        """
    )

    st.subheader("Technologies Used")

    st.markdown(
        """
        - Python
        - Streamlit
        - Pandas
        - Yahoo Finance (yfinance)
        - Google News RSS
        - FinBERT
        - Hugging Face Transformers
        - PyTorch
        - Scikit-learn
        - Random Forest Classifier
        """
    )

    st.subheader("Project Workflow")

    st.markdown(
        """
        1. Collect stock market data.
        2. Collect financial news headlines.
        3. Analyze news sentiment using FinBERT.
        4. Combine stock and sentiment features.
        5. Train a Random Forest model.
        6. Display experimental predictions using Streamlit.
        """
    )

    st.caption(
        "Developed as an educational machine learning project."
    )
