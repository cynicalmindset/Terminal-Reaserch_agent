from posix import scandir
from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()
from rich import print

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def web_search(x: str) -> str:
    """Search the web for recent and relaible information on the given topic. Return Titles , URL's and snippets"""
    res = tavily.search(query=x, max_results=5)
    out = []
    for r in res["results"]:
        out.append(
            f"Title:{r['title']}\nURL:{r['url']}\nSnippet:{r['content'][:300]}\n"
        )

    return "\n----\n".join(out)


@tool
def scrape(url: str) -> str:
    """scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"user-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:300]
    except Exception as e:
        return f"could not scrape the {str(e)}"
