from fastmcp import FastMCP
from weather import WeatherService
from location import LocationService


mcp = FastMCP(name='weather')

_weather_service = WeatherService()
_location_service = LocationService()


@mcp.tool(
    name='get_weather',
    description='Get weather of the location'
)
async def get_weather(location: str) -> dict:
    return await _weather_service.get_weather(location)


@mcp.tool(
    name='get_location',
    description='Get current location',
)
async def get_current_location() -> dict:
    return await _location_service.get_location()

