## create a mcp server with below tools:
## 1. Tool for fetching current time
## 2. Tool for rolling a dice   
## 3. Tool for generating a secure random password
## 4. Tool for reading a file and returning its content
## 5. calculator tool for performing basic arithmetic operations

from datetime import datetime
import random
import secrets, string
from xmlrpc import client
from fastmcp import FastMCP
import requests
from WeatherAPIClient import *

mcp = FastMCP(
    "MCP Server",
    description="A server that provides various tools for different tasks.",
)

@mcp.tool()
def get_current_time():
    """ Fetch the current date and time."""
    return datetime.now().strftime("%d-%m-%y %H:%M:%S %p")
@mcp.tool()
def roll_dice():
    """ Roll a dice and return a random number between 1 and 6."""
    return random.randint(1, 6)
@mcp.tool()
def generate_password(length=12):
    """Generate a secure random password of specified length."""

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += secrets.choice(characters)

    return password

@mcp.tool()
def weather_tool(location):
    """Fetch weather information for a given location."""
    client = WeatherAPIClient()

    try:
        response = client.get_current_weather(
            location=location,
            country="India"
        )

        return response

    except requests.exceptions.Timeout:
        return "Error: The Weather API request timed out."

    except requests.exceptions.ConnectionError:
        return "Error: Unable to connect to the Weather API. Check your internet connection."

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {e}"

    except requests.exceptions.RequestException as e:
        return f"Request Error: {e}"

    except ValueError as e:
        return f"Location Error: {e}"

    except Exception as e:
        return f"Unexpected Error: {e}"

    finally:
        client.close()

if __name__ == "__main__":
    print("Starting MCP server...")
    print("Am I here")
    mcp.run()