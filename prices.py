"""Download end-of-day prices for private individual use."""
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from refresh import issuers

def refresh_prices():
    folder = Path("private")
    folder.mkdir(exist_ok=True)
    for symbol in issuers:
        query = urlencode(dict(function="TIME_SERIES_DAILY", symbol=symbol, apikey=os.environ["ALPHAVANTAGE_API_KEY"]))
        with urlopen("https://www.alphavantage.co/query?" + query, timeout=30) as response:
            payload = json.load(response)
        bars = payload.get("Time Series (Daily)")
        if not bars:
            raise RuntimeError(f"{symbol}: price feed unavailable or quota exceeded. Existing files retained.")
        prices = sorted((day, float(bar["4. close"])) for day,bar in bars.items())
        stage = folder / (symbol + ".tmp")
        stage.write_text(json.dumps(prices))
        stage.replace(folder / (symbol + ".json"))
if __name__ == "__main__":
    refresh_prices()
