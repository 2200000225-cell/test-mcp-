#!/usr/bin/env python3
from fastmcp import FastMCP

# Tạo MCP server
mcp = FastMCP(name="Example MCP Server")

# Định nghĩa tool
@mcp.tool()
async def add(a: int, b: int) -> int:
    """Cộng hai số nguyên"""
    return a + b

# Chạy server
if __name__ == "__main__":
    mcp.serve()  # ✅ đây là cách đúng trong bản 2.13.0
