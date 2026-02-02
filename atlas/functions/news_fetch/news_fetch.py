try:
    import requests
    def news_fetch(query, api_key=None):
        """Fetch news articles."""
        if not api_key:
            return "Error: API key required"
        url = f"https://newsapi.org/v2/everything?q={query}&apiKey={api_key}"
        response = requests.get(url)
        return response.json() if response.status_code == 200 else "Error: Failed to fetch news"
except ImportError:
    def news_fetch(query, api_key=None):
        return "Error: requests not installed"