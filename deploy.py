"""Build a complete static snapshot, failing the deployment on upstream error."""
import os
from pathlib import Path
from shutil import copyfile
from build import build
from refresh import refresh
from prices import refresh_prices

if os.environ.get("SEC_USER_AGENT"):
    refresh()
if os.environ.get("ALPHAVANTAGE_API_KEY"):
    refresh_prices()
build()
Path("dist").mkdir(exist_ok=True)
copyfile("preview.html", "dist/index.html")
