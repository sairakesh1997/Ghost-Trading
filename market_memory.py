import pandas as pd

df = pd.read_csv(
    "market_history.csv",
    header=None
)

df.columns = [
    "Date",
    "Nifty",
    "Change",
    "Status"
]

print("="*60)
print("🧠 GHOST MEMORY ENGINE")
print("="*60)

print()

print("Records :", len(df))

print()

print(df.tail())