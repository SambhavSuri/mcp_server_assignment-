from mcp.server.fastmcp import FastMCP 
mcp = FastMCP("math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """_summary_
    Add two numbers together"""
    # Handle case where LLM passes strings instead of integers
    if isinstance(a, str):
        a = int(a)
    if isinstance(b, str):
        b = int(b)
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """_summary_
    Subtract two numbers together"""
    # Handle case where LLM passes strings instead of integers
    if isinstance(a, str):
        a = int(a)
    if isinstance(b, str):
        b = int(b)
    return a - b

if __name__ == "__main__":
    mcp.run(transport="stdio")   