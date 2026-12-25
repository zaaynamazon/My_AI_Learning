## create a mcp server with below tools:
## 1. Tool for fetching current time
## 2. Tool for rolling a dice   
## 3. Tool for generating a secure random password
## 4. Tool for reading a file and returning its content
## 5. calculator tool for performing basic arithmetic operations

from datetime import datetime
import random
import secrets, string
from fastmcp import FastMCP

mcp = FastMCP(
    "MCP Server",
    description="A server that provides various tools for different tasks.",
)

@mcp.tool()
def get_current_time():
    return datetime.now().strftime("%d-%m-%y %H:%M:%S %p")
@mcp.tool()
def roll_dice():
    return random.randint(1, 6)
@mcp.tool()
def generate_password(length=12):
    """Generate a secure random password."""

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += secrets.choice(characters)

    return password

if __name__ == "__main__":
    print("Starting MCP server...")
    print("Am I here")
    mcp.run()