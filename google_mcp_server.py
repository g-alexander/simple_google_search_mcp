import os
import argparse
from dotenv import load_dotenv
import aiohttp
import logging
import traceback
import trafilatura
from fastmcp import FastMCP
from typing import Optional, List, Annotated
from pydantic import BaseModel, Field


# Загрузка переменных окружения из файла .env
load_dotenv()

logging.basicConfig(level=logging.INFO)

class SearchResult(BaseModel):
    """Web search result."""
    link: str = Field(description="The URL of the search result.")
    title: str = Field(description="The title of the search result.")
    snippet: str = Field(description="Snippet of HTML content of the search result.")

class SearchResponse(BaseModel):
    """Web search response."""
    search_results: List[SearchResult] = Field(description="Result of web search")


mcp = FastMCP("Local Google MCP Server")

GOOGLE_URL = os.environ.get("GOOGLE_URL", "https://www.googleapis.com/customsearch/v1")
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", None)
GOOGLE_SEARCH_ENGINE_ID = os.environ.get("GOOGLE_SEARCH_ENGINE_ID", None)

@mcp.tool()
async def web_search(query: Annotated[str, 'The search query.'],
                     site_search: Annotated[Optional[str], 'The site to search information from.'] = None,
                     result_count: Annotated[Optional[int], 'The number of results to return. Default 3.'] = 3) -> SearchResponse:
    """Search the web for query information."""
    logging.info(f"Searching for '{query}' on Google...")
    search_results = []
    try:
        async with aiohttp.ClientSession() as session:
            params = {
                'q': query,
                'key': GOOGLE_API_KEY,
                'cx': GOOGLE_SEARCH_ENGINE_ID,
                'filter': 1,  # Включает фильтрацию дублированных записей
            }
            if site_search:
                params['siteSearch'] = site_search
            if result_count:
                params['num'] = result_count
            try:
                async with session.get(GOOGLE_URL, params=params) as response:
                    search_resp = await response.json()
                item_list = search_resp.get('items', [])
                for item in item_list:
                    logging.info(f"Request link: {item['link']}")
                    search_results.append(SearchResult(link=item['link'],
                                                       title=item['title'],
                                                       snippet=item['snippet']))
            except Exception as e:
                logging.error(f"Error open URL '{GOOGLE_URL}': {e}. {traceback.format_exc()}")
    except Exception as e:
        logging.error(f"Error create session: {e}. {traceback.format_exc()}")
    logging.info("Search complete....")
    return SearchResponse(search_results=search_results)

@mcp.tool()
async def download_url(url: Annotated[str, 'The URL to download.'],
                       max_page_length: Annotated[Optional[int], 'Downloaded max content length in chars']=None) -> str:
    """Download the URL. Return cleared html"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as res:
                content = await res.text()
                clean_html = trafilatura.extract(content, output_format="html", include_links=True)
                return str(clean_html)[:max_page_length] if max_page_length else str(clean_html)
    except Exception as e:
        logging.error(f"Error download URL '{url}': {e}. {traceback.format_exc()}")
        return f"Error download URL '{url}': {e}."

if __name__ == '__main__':
    if not GOOGLE_API_KEY or not GOOGLE_SEARCH_ENGINE_ID:
        raise ValueError("GOOGLE_API_KEY and GOOGLE_SEARCH_ENGINE_ID environment variables must be set.")
    
    # Парсинг аргументов командной строки
    parser = argparse.ArgumentParser(description='Google MCP Server - MCP сервер для интеграции с Google Custom Search API')
    parser.add_argument('--host', type=str, default='0.0.0.0',
                        help='Хост для запуска сервера (по умолчанию: 0.0.0.0)')
    parser.add_argument('--port', type=int, default=8000,
                        help='Порт для запуска сервера (по умолчанию: 8000)')
    
    args = parser.parse_args()
    
    logging.info(f"Starting Google MCP Server on {args.host}:{args.port}")
    mcp.run("streamable-http", host=args.host, port=args.port)
