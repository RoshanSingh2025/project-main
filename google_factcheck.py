import requests
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

def google_fact_check(query):
    try:
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("❌ GOOGLE_API_KEY missing")

        url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
        params = {
            "query": query,
            "key": api_key
        }

        res = requests.get(url, params=params, timeout=10)

        if res.status_code != 200:
            print("❌ GOOGLE API ERROR:", res.text)
            return []

        data = res.json()
        results = []

        for item in data.get("claims", []):
            for review in item.get("claimReview", []):
                results.append({
                    "publisher": review.get("publisher", {}).get("name"),
                    "rating": review.get("textualRating"),
                    "url": review.get("url")
                })

        return results[:3]

    except Exception as e:
        print("❌ GOOGLE ERROR:", str(e))
        return []