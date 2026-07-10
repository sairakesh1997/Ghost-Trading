import requests

url = "https://www.nseindia.com/api/NextApi/apiClient?functionName=getIndexData&&type=All"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.nseindia.com/"
}

session = requests.Session()

# Visit homepage first to establish a session
session.get("https://www.nseindia.com", headers=headers)

# Call the API
response = session.get(url, headers=headers)

print(response.status_code)

data = response.json()

print("=" * 50)
print("🚀 GHOST ALPHA - MARKET SNAPSHOT")
print("=" * 50)

for index in data["data"]:

    if index["indexName"] in [
        "NIFTY 50",
        "NIFTY NEXT 50",
        "NIFTY MIDCAP 100",
        "NIFTY SMLCAP 100"
    ]:

        print(f"📈 {index['indexName']}")
        print(f"   Last   : {index['last']}")
        print(f"   Open   : {index['open']}")
        print(f"   High   : {index['high']}")
        print(f"   Low    : {index['low']}")
        print(f"   Change : {index['percChange']}%")
        print()
    