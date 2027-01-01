from WeatherAPIClient import WeatherAPIClient
import requests

client = WeatherAPIClient()

try:
    response = client.get_current_weather(
        location="Hyderabad",
        country="India"
    )

    print(response)

except requests.exceptions.Timeout:
    print("Error: The Weather API request timed out.")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the Weather API. Check your internet connection.")

except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

except requests.exceptions.RequestException as e:
    print(f"Request Error: {e}")

except ValueError as e:
    print(f"Location Error: {e}")

except Exception as e:
    print(f"Unexpected Error: {e}")

finally:
    client.close()
    print("Weather API client connection closed.")