from fastmcp import FastMCP
import random

mcp = FastMCP("RemoteDemo Server")

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll n_dice and return result"""
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.tool
def sum(a: float, b: float) -> float:
    """return the sum of two a and b"""
    return a + b

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)