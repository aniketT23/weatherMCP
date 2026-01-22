# Weather Alerts MCP Server

A FastMCP server that fetches weather alert types from the National Weather Service API (weather.gov).

## Features

- **Get Weather Alert Types**: Fetch all available weather alert types from weather.gov
- **Health Check**: Simple health check endpoint for server monitoring

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd fastmcp
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file (optional):
```env
WEATHER_API_BASE=https://api.weather.gov
```

## Usage

Run the MCP server:
```bash
fastmcp run server.py
```

Or run directly with Python:
```bash
python server.py
```

## Tools

### get_weather_alert_types()
Fetches all available weather alert types from the National Weather Service API.

**Returns:**
- `source`: The API source (api.weather.gov)
- `alert_types`: List of available weather alert types

### health_check()
Simple health check to verify the server is running.

**Returns:**
- `status`: Server status (ok)
- `service`: Service name (weather-alerts-mcp)

## Requirements

- Python >= 3.9
- fastmcp
- requests
- python-dotenv

## Configuration

The server uses the following environment variables:
- `WEATHER_API_BASE`: Base URL for the Weather API (default: https://api.weather.gov)

## License

MIT
