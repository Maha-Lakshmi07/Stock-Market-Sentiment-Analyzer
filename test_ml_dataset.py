
import pandas as pd

# Step 1: Load combined dataset
df = pd.read_csv("data/combined_dataset.csv")

# Step 2: Sort by date
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Step 3: Calculate next trading day's return
df["Next_Day_Return"] = df["Daily_Return"].shift(-1)

# Step 4: Create target safely
df["Target"] = pd.Series(index=df.index, dtype="float")

df.loc[df["Next_Day_Return"] > 0, "Target"] = 1
df.loc[df["Next_Day_Return"] <= 0, "Target"] = 0

# Step 5: Remove rows with missing values
df = df.dropna(
    subset=["Daily_Return", "Next_Day_Return", "Target"]
).copy()

df["Target"] = df["Target"].astype(int)

# Step 6: Save dataset
df.to_csv("data/ml_dataset.csv", index=False)

print("ML dataset created successfully!")

print("\nTarget distribution:")
print(df["Target"].value_counts().rename(
    index={0: "DOWN", 1: "UP"}
))

print("\nDataset:")
print(df[[
    "Date",
    "Daily_Return",
    "Next_Day_Return",
    "Target"
]])

print("\nDataset shape:", df.shape)
