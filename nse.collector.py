import requests

url = "https://www.nseindia.com"

try:
    response = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0"
        }
    )

    print("Status Code:", response.status_code)
    print("Connected to NSE successfully!")

except Exception as e:
    print("Error:", e)