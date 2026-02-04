from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_tavily.tavily_search import TavilySearch
import os
from dotenv import load_dotenv
load_dotenv()

def get_web_search_tool():
    return TavilySearchResults(max_results=5)
    # return TavilySearch(max_results=5)
