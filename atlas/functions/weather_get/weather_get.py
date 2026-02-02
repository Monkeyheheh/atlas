try:
    import requests
    def weather_get(city, api_key=None):
        """Get weather data for city."""
        if not api_key:
            return "Error: API key required"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        return response.json() if response.status_code == 200 else "Error: Failed to get weather"
except ImportError:
    def weather_get(city, api_key=None):
        return "Error: requests not installed"