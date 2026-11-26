# 📈 Stock Market Sentiment Analyzer

A machine learning-based application that analyzes financial news sentiment and historical stock market data to explore the prediction of stock price direction.

## 📌 Project Overview

The Stock Market Sentiment Analyzer combines Natural Language Processing (NLP) and Machine Learning to analyze financial news and stock market trends.

It uses FinBERT to classify financial news headlines into positive, negative, and neutral sentiment. A Random Forest Classifier uses historical stock indicators and news sentiment features to predict the next trading day's stock direction as UP or DOWN.

The application is developed using Streamlit to provide an interactive dashboard.

## ✨ Features

- **Stock Data Collection:** Fetch historical stock data using Yahoo Finance.
- **Financial News Collection:** Collect recent financial headlines using Google News RSS.
- **Sentiment Analysis:** Analyze news headlines using the FinBERT model.
- **Sentiment Visualization:** Display positive, negative, and neutral news counts.
- **Machine Learning:** Train a Random Forest Classifier for stock direction prediction.
- **Interactive Dashboard:** Explore results through a Streamlit web application.
- **Data Export:** Download analyzed news results as a CSV file.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application |
| Pandas | Data processing |
| Yahoo Finance (yfinance) | Stock market data |
| Google News RSS | Financial news collection |
| FinBERT | Financial sentiment analysis |
| Hugging Face Transformers | NLP model support |
| PyTorch | Deep learning framework |
| Scikit-learn | Machine learning |
| Random Forest | Stock direction classification |
| Joblib | Saving and loading the trained model |

## ⚙️ Project Workflow

1. Collect historical stock market data.
2. Retrieve recent financial news headlines.
3. Analyze news sentiment using FinBERT.
4. Combine stock market indicators with news sentiment features.
5. Prepare the dataset with next-day UP/DOWN labels.
6. Train and evaluate the Random Forest model.
7. Save the trained model.
8. Display sentiment analysis and experimental predictions through Streamlit.

## 📂 Project Structure

```text
Stock_Market_Sentiment_Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
│   ├── sentiment_model.py
│   └── stock_prediction_model.pkl
│
├── modules/
│   ├── stock_data.py
│   ├── news_collector.py
│   └── combined_data.py
│
├── data/
│   ├── combined_dataset.csv
│   ├── ml_dataset.csv
│   └── analyzed_news.csv
│
└── venv/
```

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Stock_Market_Sentiment_Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 🤖 Machine Learning Model

The project uses a Random Forest Classifier to classify the next trading day's stock direction.

**Input Features:**
- Open price
- High price
- Low price
- Close price
- Trading volume
- Dividends
- Stock splits
- Daily stock return
- Positive news count
- Negative news count
- Neutral news count

**Output:**
- UP (1)
- DOWN (0)

## ⚠️ Limitations

- Historical financial news coverage is limited.
- The current trained prediction model is based on TCS stock data.
- The model's prediction performance requires further improvement and validation.
- Recent news features may not perfectly match the historical training data.
- Predictions are experimental and must not be considered financial advice.

## 🔮 Future Enhancements

- Improve historical financial news collection.
- Increase the number of supported companies.
- Explore additional machine learning algorithms.
- Improve prediction accuracy through better feature engineering and validation.
- Deploy the application online.
- Add real-time stock market monitoring.

## 👩‍💻 Author

**M. Mahalakshmi**  
Department of Computer Science and Engineering – Cyber Security

## 📄 Disclaimer

This project is developed for educational and academic purposes. Stock market predictions are experimental and should not be used as the sole basis for investment decisions.