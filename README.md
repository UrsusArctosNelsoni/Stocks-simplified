# Stocks Simplified
Run python3 build.py and open preview.html. The initial universe is AAPL, AMZN, KO, MSFT and RDDT. Dashboard watch lists and research notes live in the browser. build.py embeds the reusable models.js, app.js and issuer snapshots in a single offline page.

## Nightly connections
1. In the Stocks Vercel project set SEC_USER_AGENT to your project name and contact email. EDGAR requires no key. Each build fetches one company-facts response per covered issuer. The build date and fiscal period are displayed separately.
2. For end-of-day prices only, configure ALPHAVANTAGE_API_KEY as a server-side Vercel environment variable after confirming display rights. The key is never embedded. The consumer price adapter requests one compact unadjusted daily series per issuer per build. A private personal entitlement is insufficient for a public app. Without a key, financial analysis still runs and a comparison price can be entered manually for reverse DCF.
3. After merging, create a Vercel deploy hook for main, and put its URL in the GitHub Actions secret STOCKS_VERCEL_DEPLOY_HOOK. The scheduled job triggers a build at 09:27 UTC daily. Use workflow_dispatch to test once. Check the resulting Vercel deployment status. A successful hook call means the build was queued. A failed fetch aborts the build, leaving the previous successful deployment serving its dated snapshot. Before configuration the committed SEC snapshots work offline.
4. Verify AMZN valuation, KO payout coverage, RDDT short history and a missing price. The interactive DCF assumes CFO less capex is an equity cash-flow proxy. It discounts annual flows plus an exit multiple, per diluted weighted-average share. Reverse DCF solves for growth matching the supplied price. Phase thresholds are independent and disclosed in the UI.

## Costs and limitations
SEC financial facts update when filings arrive. Use nightly bulk files when expanding beyond this small universe. Free Alpha Vantage has a standard 25-call daily allowance: five issuers consume five calls per build, including preview builds when enabled. Scope the price key to production to avoid wasting quota. Do not run a ticker-by-ticker nightly scan across thousands of stocks. A licensed bulk EOD provider with corporate actions and permitted display is the next purchase only if coverage demands it.
https://www.sec.gov/search-filings/edgar-application-programming-interfaces
https://www.alphavantage.co/support/
https://www.alphavantage.co/terms_of_service/

The reference audit inventory and data-source findings are in audit/. Raw screenshots stay private. Detailed global statements, adjusted benchmark returns, forward consensus, event calendars, normalized dividend streaks and sector-adjusted safety scores need broader inputs and additional implementation. Qualitative research uses local notes. There is no AI provider, live quote service or database requirement.
