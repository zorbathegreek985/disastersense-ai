import os

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city: str) -> pd.DataFrame | None:
    """Fetch current weather for a city from OpenWeather API."""
    if not API_KEY:
        return None

    if not city or not city.strip():
        return None

    try:
        url = (
            "https://api.openweathermap.org/data/2.5/weather"
            f"?q={city.strip()}&appid={API_KEY}&units=metric"
        )
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        weather = {
            "city": city.strip(),
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "rainfall": data.get("rain", {}).get("1h", 0),
            "wind_speed": data["wind"]["speed"],
            "latitude": data["coord"]["lat"],
            "longitude": data["coord"]["lon"],
        }
        return pd.DataFrame([weather])

    except (requests.RequestException, KeyError, ValueError):
        return None
