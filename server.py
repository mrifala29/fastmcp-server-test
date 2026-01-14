from __future__ import annotations

import os

from fastmcp import FastMCP
from starlette.responses import JSONResponse

mcp = FastMCP("SimpleStreamableHttpMCP")


@mcp.tool
def hello(name: str) -> str:
    return f"Hello, {name}!"


@mcp.tool
def add(a: float, b: float) -> float:
    return a + b


@mcp.custom_route("/health", methods=["GET"])
async def health_check(request):
    return JSONResponse({"status": "healthy", "service": "mcp-server"})


if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8000"))
    mcp.run(transport="http", host=host, port=port, path="/mcp")
