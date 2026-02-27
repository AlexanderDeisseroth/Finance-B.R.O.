import requests
import json


url = "https://data.alpaca.markets/v2/stocks/bars?symbols=MPLT&timeframe=1Min&start=2015-01-03T00%3A00%3A00Z&end=2026-01-03T00%3A00%3A00Z&limit=1000&adjustment=raw&feed=iex&sort=asc"

headers = {
    "accept": "application/json",
    "APCA-API-KEY-ID": "PKED2N5P6KFDMPZN2NEY5DE7MN",
    "APCA-API-SECRET-KEY": "3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C"
}

# {"action": "auth", "key": "PKED2N5P6KFDMPZN2NEY5DE7MN", "secret": "3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C"}
# {"action":"subscribe","bars":["AAPL"],"quotes":["AAPL"]}
{"action": "listen","data": {"streams": ["trade_updates"]}}
response = requests.get(url, headers=headers)

print(response.text)

with open("output.json", "w") as file:
    json.dump(json.loads(response.text), file)
