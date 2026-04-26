import yfinance as yf

class FinMarket:
    def get_market_summary(self, ticker_symbol):
        try:
            stock = yf.Ticker(ticker_symbol)
            # Use basic info if fast_info fails
            price = stock.fast_info.get('last_price')
            if price is None:
                return {"error": "Data Unavailable"}
                
            return {
                "ticker": ticker_symbol,
                "price": round(price, 2),
                "change": round(stock.fast_info.get('year_change', 0) * 100, 2),
                "currency": stock.fast_info.get('currency', 'USD')
            }
        except Exception:
            return {"error": "Invalid Ticker"}