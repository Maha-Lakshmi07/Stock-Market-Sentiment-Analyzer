
import pandas as pd
import joblib
import os

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Step 1: Load ML dataset
df = pd.read_csv("data/ml_dataset.csv")

# Step 2: Define stock-only features
stock_features = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
    "Dividends",
    "Stock Splits",
    "Daily_Return"
]

# Step 3: Define stock + news features
all_features = stock_features + [
    "Negative_News",
    "Neutral_News",
    "Positive_News"
]

y = df["Target"]

# Step 4: Split data chronologically
split_index = int(len(df) * 0.8)

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

X_stock_train = df[stock_features].iloc[:split_index]
X_stock_test = df[stock_features].iloc[split_index:]

X_all_train = df[all_features].iloc[:split_index]
X_all_test = df[all_features].iloc[split_index:]

print("Training records:", len(y_train))
print("Testing records:", len(y_test))

# Step 5: Function to train and evaluate
def evaluate_model(X_train, X_test, y_train, y_test, name):

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n" + "=" * 45)
    print(name)
    print("=" * 45)

    print("Accuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        target_names=["DOWN", "UP"],
        zero_division=0
    ))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    return model, accuracy


# Step 6: Evaluate stock-only model
stock_model, stock_accuracy = evaluate_model(
    X_stock_train,
    X_stock_test,
    y_train,
    y_test,
    "STOCK FEATURES ONLY"
)

# Step 7: Evaluate stock + news model
combined_model, combined_accuracy = evaluate_model(
    X_all_train,
    X_all_test,
    y_train,
    y_test,
    "STOCK + NEWS SENTIMENT FEATURES"
)

# Step 8: Compare results
print("\nMODEL COMPARISON")
print("-------------------------")
print("Stock-only accuracy:", round(stock_accuracy * 100, 2), "%")
print("Stock + news accuracy:", round(combined_accuracy * 100, 2), "%")

# Step 9: Save combined model
os.makedirs("models", exist_ok=True)

joblib.dump(
    combined_model,
    "models/stock_prediction_model.pkl"
)

print("\nCombined model saved successfully!")
