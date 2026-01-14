# Simple FastMCP (HTTP Streamable)

## Endpoint
- MCP endpoint: `http://localhost:8000/mcp`
- Health check: `http://localhost:8000/health`

## Run locally
1) Create venv + install deps

2) Run server
- `python server.py`

Server default:
- host: `0.0.0.0`
- port: `8000`
- path: `/mcp`

Optional env:
- `HOST`
- `PORT`

## Test with a client (connect ke agent)
Contoh MCP client (Python) yang connect via **Streamable HTTP**:

```python
import asyncio

from fastmcp.client import Client
from fastmcp.client.transports import StreamableHttpTransport


async def main():
    transport = StreamableHttpTransport(url="http://localhost:8000/mcp")
    client = Client(transport)

    async with client:
        result = await client.call_tool("hello", {"name": "MSI"})
        print(result)

        result = await client.call_tool("add", {"a": 2, "b": 3.5})
        print(result)


asyncio.run(main())
```

## Online via ngrok
1) Start server lokal:
- `python server.py`

2) Jalankan ngrok untuk port 8000:
- `ngrok http 8000`

3) Ambil URL forwarding HTTPS dari ngrok, misalnya:
- `https://abcd-xx-yy-zz.ngrok-free.app`

4) MCP endpoint publik kamu jadi:
- `https://abcd-xx-yy-zz.ngrok-free.app/mcp`

Lalu di agent/client ganti `url` ke URL ngrok tersebut.

## Catatan
- Transport yang dipakai adalah `transport="http"` (Streamable HTTP) sesuai dokumentasi FastMCP.
