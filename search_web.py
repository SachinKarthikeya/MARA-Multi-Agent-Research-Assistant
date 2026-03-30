from dotenv import load_dotenv
import requests
import os

load_dotenv()

API_KEY = os.getenv("SERPAPI_API_KEY")
URL = "https://serpapi.com/search"

def search_info(topic):
    params = {
        "q": topic,
        "api_key": API_KEY,
        "engine": "google"
    }

    response = requests.get(URL, params=params, timeout=15)
    data = response.json()

    results = []
    for res in data.get("organic_results", [])[:5]:
        results.append({
            "title": res.get("title"),
            "snippet": res.get("snippet"),
            "link": res.get("link")
        })

    return results