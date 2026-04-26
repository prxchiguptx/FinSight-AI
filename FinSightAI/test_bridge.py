from modules.market import FinMarket

market = FinMarket()
# Let's simulate what Gemini will find
test_tickers = ["MCD", "ADANIENT.NS", "MSFT"]

print("--- Live Market Feed ---")
for t in test_tickers:
    data = market.get_market_summary(t)
    print(f"{data.get('ticker')}: ${data.get('price')} ({data.get('change')}%)")