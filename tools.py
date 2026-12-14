import os
from langchain.tools import tool
import requests
from bs4 import BeautifulSoup 
from tavily import TavilyClient

from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")
tavily_client = TavilyClient(api_key=tavily_api_key)

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a given topic.
       Returns Titles, URLS and Snippets of the top 5 results."""
    response = tavily_client.search(query = query, num_results = 5)

    output = []
    for result in response['results']:
        title = result['title']
        url = result['url']
        snippet = result['snippet']
        output.append(f"Title: {title}\nURL: {url}\nSnippet: {snippet}\n")
    return "\n".join(output)

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"