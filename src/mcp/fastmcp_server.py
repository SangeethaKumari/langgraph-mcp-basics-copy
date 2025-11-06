# -------------------------------------------------------------------------------------------
#  Copyright (c) 2024.  SupportVectors AI Lab
#
#  This code is part of the training material, and therefore part of the intellectual property.
#  It may not be reused or shared without the explicit, written permission of SupportVectors.
#
#  Use is limited to the duration and purpose of the training at SupportVectors.
#
#  Author: SupportVectors AI Training
# -------------------------------------------------------------------------------------------

"""
This builds an mcp server using the fastmcp v2 library.

To call the tools from a client once the server is running, send HTTP requests to the server's
endpoint. For example, to use the 'multiply' tool, send a POST request to 'http://127.0.0.1:9000/mcp/multiply'
with a JSON payload containing the parameters 'a' and 'b'. Similarly, to use the 'greet' tool,
send a POST request to 'http://127.0.0.1:9000/mcp/greet' with a JSON payload containing the parameter 'name'.

For more details, refer to the FastMCP documentation: https://gofastmcp.com/clients/client

Apart from the multiply and greet tools that are defined within this file, this server also exposes the following tools:
- transcribe_whisper: Transcribe an audio file using OpenAI Whisper. (from whisper_tool.py)
- newsapi_search: Fetch news articles from NewsAPI.org for a given query/topic. (from newsapi_func.py)
"""

from fastmcp import FastMCP
from tools.serper_tool import fetch_serper_news
from tools.add_tool import add

mcp = FastMCP(name="newsapi mcp server")

@mcp.tool()
def addition(a: int, b: int) -> int:
    """
    Add two numbers together.
    """
    return add(a, b)

@mcp.tool
def serper_search(query: str) -> str:
    """
    Fetch recent news articles using the Serper API for a given query.
    """
    return fetch_serper_news(query)

if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=9000)