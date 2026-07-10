import requests

url = "https://www.nseindia.com/api/marketStatus"

headers = {
    "User-Agent": "Mozilla/5.0"
}

session = requests.Session()

session.get(
    "https://www.nseindia.com",
    headers=headers
)

response = session.get(
    url,
    headers=headers
)

print(response.status_code)

data = response.json()

print("="*60)
print("🚀 GHOST MARKET STATUS")
print("="*60)

print()

print("NIFTY Close :",
      data["marketState"][0]["last"])

print("Status :",
      data["marketState"][0]["marketStatus"])

print()

print("Gift Nifty :",
      data["marketState"][0]["tradeDate"])