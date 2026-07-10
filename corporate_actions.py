import requests

url = "https://www.nseindia.com/api/corporates-announcements-mfdebtcompany"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Referer": "https://www.nseindia.com/",
}

session = requests.Session()

# First visit NSE homepage to establish cookies
session.get("https://www.nseindia.com", headers=headers)

# Get corporate announcements
response = session.get(url, headers=headers)

print("Status :", response.status_code)

data = response.json()

for item in data[:10]:
    print(item)
    print("=" * 80)
    print(type(data))
print(len(data))
print(data[:5])