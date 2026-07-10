import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}

session = requests.Session()

session.get(
    "https://www.nseindia.com",
    headers=headers
)

url = "https://www.nseindia.com/api/marketStatus"

response = session.get(
    url,
    headers=headers
)

data = response.json()

market = data["marketState"][0]

print("="*65)
print("🚀 GHOST ALPHA v0.0.2")
print("="*65)

print()

print("📈 NIFTY CLOSE      :", market["last"])
print("📊 CHANGE %         :", market["percentChange"])
print("🕒 MARKET STATUS    :", market["marketStatus"])
print("📅 LAST UPDATE      :", market["tradeDate"])

print()
print("🏢 COMPANY DATABASE :", "17361 Records")
print("🤖 AI ENGINE        : UNDER DEVELOPMENT")

print()
print("="*65)
if market["percentChange"] > 1:
    bias = "🟢 STRONGLY BULLISH"
elif market["percentChange"] > 0:
    bias = "🟢 BULLISH"
else:
    bias = "🔴 BEARISH"

print("🔥 MARKET BIAS   :", bias)
import pandas as pd

history = pd.read_csv(
    "market_history.csv",
    header=None
)

records = len(history)

print("🧠 MEMORY RECORDS :", records)