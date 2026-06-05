from mcp.server.fastmcp import FastMCP


mcp = FastMCP("weather")


@mcp.tool()
async def get_weather(location: str) -> str:
    """Get weather for location"""
    return "It's always sunny in Brasov"


if __name__ == "__main__":
    mcp.run(transport="sse")