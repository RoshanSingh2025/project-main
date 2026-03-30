from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("❌ TAVILY_API_KEY missing")

client = TavilyClient(api_key=api_key)

def search_tavily(query):
    try:
        res = client.search(query=query, max_results=5)
        return res.get("results", [])
    except Exception as e:
        print("❌ TAVILY ERROR:", str(e))
        return []