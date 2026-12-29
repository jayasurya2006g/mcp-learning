import asyncio
import os
import httpx
from dotenv import load_dotenv
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
load_dotenv()
token=os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
url="https://api.githubcopilot.com/mcp/"

async def main():
    headers = {"Authorization": f"Bearer {os.environ['GITHUB_PERSONAL_ACCESS_TOKEN']}"}
    async with httpx.AsyncClient(headers=headers,timeout=30) as http_client:
        transport=streamable_http_client(url,http_client=http_client)
        async with Client(transport) as client:
            tools=await client.list_tools()
            # print(len(tools))
            for tools in tools.tools:
                print(tools.name)



if __name__=="__main__":
    asyncio.run(main())
