# Stocks Simplified

Run `python3 build.py` and open preview.html in a browser. No packages or server are required. The offline preview embeds actual AAPL, MSFT and RDDT annual SEC facts. Search the covered universe by name or symbol and select a ticker. The profitability filter uses latest reported annual net income. Hover over a value for its filing date. Comparative amounts use the most recent selected filing for each fiscal period. Some issuers use custom tags outside this mapping.

To refresh fundamentals, set SEC_USER_AGENT to your name and contact email, run `python3 refresh.py`, then rebuild. To load compact daily unadjusted closing prices for private testing, set ALPHAVANTAGE_API_KEY in your environment, run `python3 prices.py`, then rebuild. Failed requests retain previously downloaded files. Prices and the generated preview are excluded from Git.

## Data coverage
SEC company facts are free without a key, update as filings arrive, and have nightly bulk downloads. XBRL history depends on issuer and tag. Net income and EPS are reported earnings, and filings do not supply consensus forecasts or daily market prices. Reported dividend amounts and split disclosures are insufficient to reconstruct a complete ex-date or split-adjusted history. Annual statement extracts here are limited to five lines and three US issuers.

Alpha Vantage's standard free quota is 25 requests/day. Compact daily OHLC covers the latest 100 trading days per symbol when entitled. That can serve occasional individual pages. A daily all-market scan requires bulk coverage or a higher-volume feed. Realtime or 15-minute delayed US prices require premium entitlements. The default license covers private non-commercial use. Obtain written commercial display terms before incorporating prices, corporate actions, or analyst estimates into a shared app. Dividend, split and estimates endpoints exist; their history, completeness, entitlements and commercial pricing were not verified for this project.

Sources: https://www.sec.gov/search-filings/edgar-application-programming-interfaces · https://www.alphavantage.co/documentation/ · https://www.alphavantage.co/support/ · https://www.alphavantage.co/terms_of_service/

The reference URL failed before the sign-in form loaded. Its routes, controls, sources, formulas and Pro coverage remain unverified.
