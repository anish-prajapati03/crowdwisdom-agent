from apify_client import ApifyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

def scrape_website(url) -> str:
    """Scrape website content"""
    run = client.actor("apify/website-content-crawler").call(
        run_input={"startUrls": [{"url": url}]}
    )

    data = []
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        data.append(item.get("text", ""))

    return " ".join(data[:5])


def search_reddit(query):
    run = client.actor("apify/reddit-scraper").call(
        run_input={"query": query, "limit": 5}
    )

    posts = []
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        posts.append({
            "text": item.get("title", "") + " " + item.get("text", ""),
            "url": item.get("url")
        })

    return posts