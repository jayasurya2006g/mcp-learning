import httpx2
import asyncio
import json
import os
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from dotenv import load_dotenv
load_dotenv()
token=os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
url = "https://api.githubcopilot.com/mcp/"
async def main():
    headers = {"Authorization": f"Bearer {token}"}
    async with httpx2.AsyncClient(headers=headers,timeout=30) as http_client:
        transport=streamable_http_client(url,http_client=http_client)
        async with Client(transport) as client:
             tools=await client.list_tools()
             result = await client.call_tool(
                "search_repositories",
                {"query": "user:jayasurya2006g", "perPage": 100},
            )

             if result.is_error:
                print("Failed:", result.content[0].text)
             else:
                data = json.loads(result.content[0].text)
                for repo in data["items"]:
                  print(repo["name"])
if __name__=="__main__":
    asyncio.run(main())