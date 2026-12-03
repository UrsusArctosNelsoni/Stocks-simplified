import json
from pathlib import Path

def build():
    stocks = []
    for file in sorted(Path("data").glob("*.json")):
        stock = json.loads(file.read_text())
        prices = Path("private") / file.name
        if prices.exists():
            stock["prices"] = json.loads(prices.read_text())
        stocks.append(stock)
    html = Path("template.html").read_text().replace("MODELS_HERE", Path("models.js").read_text()).replace("APP_HERE", Path("app.js").read_text())
    Path("preview.html").write_text(html.replace("STOCK_DATA_HERE", json.dumps(stocks).replace("<", r"\u003c")))

if __name__ == "__main__":
    build()
