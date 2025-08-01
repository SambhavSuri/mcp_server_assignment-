from mcp.server.fastmcp import FastMCP
import httpx

mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather for a given location using wttr.in API"""
    try:
        # Using wttr.in API for weather data
        url = f"https://wttr.in/{location}?format=3"
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            
        if response.status_code == 200:
            weather_info = response.text.strip()
            return f"Weather for {location}:\n{weather_info}"
        else:
            return f"Sorry, I couldn't get weather data for {location}. Please check the location name and try again."
            
    except Exception as e:
        return f"Error getting weather for {location}: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport="stdio")