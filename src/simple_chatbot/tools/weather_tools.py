
import requests
from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get current weather information for a city."""

    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    weather_url = "https://api.open-meteo.com/v1/forecast"

    try:
        # Find the city's geographical coordinates
        geo_response = requests.get(
            geo_url,
            params={
                "name": city,
                "count": 1,
                "language": "en"
            },
            timeout=10
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return f"City '{city}' not found."

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        city_name = location["name"]
        country = location.get("country", "")

        # Fetch current weather information
        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "precipitation,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "timezone": "auto"
            },
            timeout=10
        )
        weather_response.raise_for_status()

        weather_data = weather_response.json()
        current = weather_data["current"]

        return (
            f"Current Weather in {city_name}, {country}\n"
            f"Temperature: {current['temperature_2m']} °C\n"
            f"Feels Like: {current['apparent_temperature']} °C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Wind Speed: {current['wind_speed_10m']} km/h\n"
            f"Precipitation: {current['precipitation']} mm\n"
            f"Weather Code: {current['weather_code']}"
        )

    except requests.exceptions.Timeout:
        return "Weather service timed out. Please try again later."

    except requests.exceptions.RequestException:
        return "Unable to retrieve weather information. Please try again later."

    except (KeyError, ValueError):
        return "Received an unexpected response from the weather service."
