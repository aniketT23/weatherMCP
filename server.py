import os
import requests
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

WEATHER_API_BASE = os.getenv("WEATHER_API_BASE", "https://api.weather.gov")

mcp = FastMCP("Weather Alerts MCP Server")

@mcp.tool()
def get_weather_alert_types() -> dict:
    """
    Fetch all available weather alert types from weather.gov
    """
    url = f"{WEATHER_API_BASE}/alerts/types"

    headers = {
        "User-Agent": "weather-alerts-mcp (contact: dev@example.com)",
        "Accept": "application/geo+json"
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    return {
        "source": "api.weather.gov",
        "alert_types": response.json()
    }


@mcp.tool()
def health_check() -> dict:
    """
    Simple health check for MCP server
    """
    return {
        "status": "ok",
        "service": "weather-alerts-mcp"
    }


if __name__ == "__main__":
    mcp.run()
