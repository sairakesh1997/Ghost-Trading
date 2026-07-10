import yfinance as yf

sp500 = yf.Ticker("^GSPC")
nasdaq = yf.Ticker("^IXIC")
dow = yf.Ticker("^DJI")

print("="*60)
print("🌍 GLOBAL MARKETS")
print("="*60)

for name, ticker in [
    ("S&P 500", sp500),
    ("NASDAQ", nasdaq),
    ("DOW JONES", dow)
]:

    data = ticker.history(period="2d")

    close = data["Close"].iloc[-1]
    prev = data["Close"].iloc[-2]

    change = ((close-prev)/prev)*100

    print()
    print(name)
    print("Close :", round(close,2))
    print("Change :", round(change,2), "%")