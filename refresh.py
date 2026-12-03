"""Refresh retained annual company facts from EDGAR, one issuer at a time."""
import datetime
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

issuers = {"AAPL": 320193, "MSFT": 789019, "RDDT": 1713445, "AMZN": 1018724, "KO": 21344}
metrics = {
    "Revenue": ["RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet", "Revenues"],
    "Net income": ["NetIncomeLoss"],
    "Operating income": ["OperatingIncomeLoss"],
    "Capital expenditures": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
    "Dividends paid": ["PaymentsOfDividendsCommonStock", "PaymentsOfDividends"],
    "Diluted shares": ["WeightedAverageNumberOfDilutedSharesOutstanding"],
    "Buybacks": ["PaymentsForRepurchaseOfCommonStock"],
    "Assets": ["Assets"],
    "Liabilities": ["Liabilities"],
    "Operating cash flow": ["NetCashProvidedByUsedInOperatingActivities"],
}
def annual(facts, tags):
    years = {}
    for tag in tags:
        for row in facts.get(tag, {}).get("units", {}).get("shares" if tag == "WeightedAverageNumberOfDilutedSharesOutstanding" else "USD", []):
            if row["form"] != "10-K":
                continue
            if "start" in row:
                days = (datetime.date.fromisoformat(row["end"]) - datetime.date.fromisoformat(row["start"])).days
                if not 340 <= days <= 380:
                    continue
            key = row["end"]
            if key not in years or row["filed"] > years[key]["filed"]:
                years[key] = {k:row[k] for k in ("val","filed","accn")}
    return years

def refresh():
    for symbol,cik in issuers.items():
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010}.json"
        request = Request(url,headers={"User-Agent":os.environ["SEC_USER_AGENT"]})
        with urlopen(request,timeout=45) as response:
            raw = json.load(response)
        data = {"symbol":symbol,"name":raw["entityName"],"source":url,"retrieved":datetime.datetime.now(datetime.timezone.utc).date().isoformat(),"metrics":{label:annual(raw["facts"]["us-gaap"],tags) for label,tags in metrics.items()}}
        destination = Path("data") / f"{symbol}.json"
        stage = destination.with_suffix(".tmp")
        stage.write_text(json.dumps(data))
        stage.replace(destination)
if __name__ == "__main__":
    refresh()
