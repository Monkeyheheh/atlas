try:
    import requests
    def stock_price(symbol):
        """Get stock price (using free API)."""
        url = f"https://api.finhub.io/api/v1/quote?symbol={symbol}&token=demo"
        response = requests.get(url)
        return response.json() if response.status_code == 200 else "Error: Failed to get stock price"
except ImportError:
    def stock_price(symbol):
        return "Error: requests not installed"