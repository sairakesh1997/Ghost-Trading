import yfinance as yf
import pandas as pd
from ta.trend import EMAIndicator, MACD
from ta.momentum import RSIIndicator

# -------------------------------
# Download NIFTY 50 data
# -------------------------------
symbol = "^NSEI"

df = yf.download(
    symbol,
    period="10d",
    interval="5m",
    auto_adjust=True,
    progress=False
)

# Check if data is available
if df.empty:
    print("❌ No data downloaded.")
    exit()

# Flatten MultiIndex columns if present
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

# -------------------------------
# Calculate Indicators
# -------------------------------
df["EMA20"] = EMAIndicator(df["Close"], window=20).ema_indicator()
df["EMA50"] = EMAIndicator(df["Close"], window=50).ema_indicator()
df["RSI"] = RSIIndicator(df["Close"], window=14).rsi()

macd = MACD(df["Close"])
df["MACD"] = macd.macd()
df["MACD_SIGNAL"] = macd.macd_signal()

# Remove rows with NaN values
df = df.dropna()

latest = df.iloc[-1]

# -------------------------------
# Print Indicator Values
# -------------------------------
print("\n========== NIFTY 50 ==========")
print(f"Close        : {latest['Close']:.2f}")
print(f"EMA20        : {latest['EMA20']:.2f}")
print(f"EMA50        : {latest['EMA50']:.2f}")
print(f"RSI          : {latest['RSI']:.2f}")
print(f"MACD         : {latest['MACD']:.2f}")
print(f"MACD Signal  : {latest['MACD_SIGNAL']:.2f}")

# -------------------------------
# Individual Conditions
# -------------------------------
cond1 = latest["Close"] > latest["EMA20"]
cond2 = latest["EMA20"] > latest["EMA50"]
cond3 = latest["RSI"] > 55
cond4 = latest["MACD"] > latest["MACD_SIGNAL"]

print("\nConditions")
print("------------------------")
print(f"Price > EMA20      : {cond1}")
print(f"EMA20 > EMA50      : {cond2}")
print(f"RSI > 55           : {cond3}")
print(f"MACD > Signal      : {cond4}")

# -------------------------------
# Trading Decision
# -------------------------------
if cond1 and cond2 and cond3 and cond4:

    entry = latest["Close"]
    stoploss = entry - 50
    target = entry + 100

    print("\n🟢 BUY SIGNAL")
    print(f"Entry      : {entry:.2f}")
    print(f"Stop Loss  : {stoploss:.2f}")
    print(f"Target     : {target:.2f}")

else:
    print("\n🔴 NO TRADE")