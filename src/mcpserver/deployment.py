from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Deployment MCP SERVER")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b
