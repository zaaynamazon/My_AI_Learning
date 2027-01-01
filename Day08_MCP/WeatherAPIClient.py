'''API KEy:  '1a77b02cdbeb439991f42716251808'

import requests

res = requests.get('https://api.weatherapi.com/v1/current.json?key=1a77b02cdbeb439991f42716251808&q=London')
print(res.json())
'''

import requests
import json


class WeatherAPIClient:

    def __init__(self):
        self.geocoding_url = (
            "https://geocoding-api.open-meteo.com/v1/search"
        )

        self.weather_url = (
            "https://api.open-meteo.com/v1/forecast"
        )

        self.session = requests.Session()

    # ----------------------------------
    # 1. Find location coordinates
    # ----------------------------------
    def get_coordinates(self, location, country=None):

        params = {
            "name": location,
            "count": 10,
            "language": "en",
            "format": "json"
        }

        response = self.session.get(
            self.geocoding_url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        results = data.get("results", [])

        if not results:
            raise ValueError(
                f"Location not found: {location}"
            )

        # Match country when supplied
        if country:
            matches = [
                item for item in results
                if item.get("country", "").lower()
                == country.lower()
            ]

            if not matches:
                raise ValueError(
                    f"{location} not found in {country}"
                )

            selected = matches[0]
        else:
            selected = results[0]

        return {
            "name": selected["name"],
            "country": selected.get("country"),
            "latitude": selected["latitude"],
            "longitude": selected["longitude"]
        }

    # ----------------------------------
    # 2. Get current weather
    # ----------------------------------
    def get_current_weather(self, location, country=None):

        # Get coordinates
        coordinates = self.get_coordinates(
            location,
            country
        )

        params = {
            "latitude": coordinates["latitude"],
            "longitude": coordinates["longitude"],

            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "precipitation,"
                "weather_code,"
                "wind_speed_10m"
            ),

            "timezone": "auto"
        }

        response = self.session.get(
            self.weather_url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        weather = response.json()

        # Prepare structured output
        result = {
            "location": coordinates["name"],
            "country": coordinates["country"],
            "coordinates": {
                "latitude": coordinates["latitude"],
                "longitude": coordinates["longitude"]
            },
            "weather": weather.get("current", {}),
            "units": weather.get("current_units", {})
        }

        return result

    # ----------------------------------
    # 3. Close HTTP session
    # ----------------------------------
    def close(self):
        self.session.close()



