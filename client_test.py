import asyncio

from fastmcp.client import Client
from fastmcp.client.transports import StreamableHttpTransport


async def main():
    transport = StreamableHttpTransport(
        url="https://theosophic-nena-thirdly.ngrok-free.dev/mcp"
    )
    client = Client(transport)

    async with client:
        print(await client.call_tool("hello", {"name": "MSI"}))
        print(await client.call_tool("add", {"a": 2, "b": 3.5}))


asyncio.run(main())