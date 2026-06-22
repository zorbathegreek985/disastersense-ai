from __future__ import annotations

from urllib.parse import quote

import pandas as pd
import requests

from utils.env_config import debug_env_status, get_env, load_project_env

load_project_env()
debug_env_status()

API_KEY = get_env("OPENWEATHER_API_KEY")


def _redact_url(url: str) -> str:
    if not API_KEY:
        return url
    return url.replace(API_KEY, "REDACTED")


def get_weather(city: str) -> tuple[pd.DataFrame | None, str | None]:
    """Fetch current weather for a city from OpenWeather API.

    Always returns (dataframe, error_message).
    On success: (DataFrame, None). On failure: (None, error string).
    """
    if not API_KEY:
        return None, (
            "OPENWEATHER_API_KEY is missing. Add it to .env at the project root."
        )

    if not city or not city.strip():
        return None, "City name is empty."

    city_query = quote(city.strip())
    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city_query}&appid={API_KEY}&units=metric"
    )
    print(f"[weather] request URL: {_redact_url(url)}")

    response: requests.Response | None = None
    try:
        response = requests.get(url, timeout=20)
        print(f"[weather] response status: {response.status_code}")

        if not response.ok:
            print(f"[weather] response body: {response.text[:500]}")
            if response.status_code == 401:
                return None, "OpenWeather rejected the API key (401 Unauthorized)."
            if response.status_code == 404:
                return None, f"City not found: {city.strip()}"
            return None, (
                f"OpenWeather request failed ({response.status_code}): "
                f"{response.text[:200]}"
            )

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
        print("RETURNING SUCCESS")
        return pd.DataFrame([weather]), None

    except requests.Timeout:
        print("[weather] request timed out after 20s")
        return None, "OpenWeather request timed out. Check your network and try again."
    except requests.RequestException as exc:
        print(f"[weather] request error: {exc}")
        return None, f"OpenWeather network error: {exc}"
    except (KeyError, ValueError, TypeError) as exc:
        print(f"[weather] response parse error: {exc}")
        if response is not None:
            print(f"[weather] response body: {response.text[:500]}")
        return None, f"Unexpected OpenWeather response format: {exc}"
    except Exception as exc:
        print("FINAL EXCEPTION BLOCK REACHED")
        print(f"[weather] unexpected error: {type(exc).__name__}: {exc}")
        if response is not None:
            print(f"[weather] response body: {response.text[:500]}")
        return None, f"Weather API error: {exc}"
