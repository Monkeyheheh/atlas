try:
    import requests
    def crypto_price(symbol):
        """Get cryptocurrency price."""
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={symbol}&vs_currencies=usd"
        response = requests.get(url)
        return response.json() if response.status_code == 200 else "Error: Failed to get crypto price"
except ImportError:
    def crypto_price(symbol):
        return "Error: requests not installed"