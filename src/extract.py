import os, json, datetime, requests
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")
REGION = os.getenv("REGION_CODE", "IN")

def extract(region=REGION, max_results=50):
    url = "https://www.googleapis.com/youtube/v3/videos"
    params = {
        "part": "snippet,statistics,contentDetails",
        "chart": "mostPopular",
        "regionCode": region,
        "maxResults": max_results,
        "key": API_KEY
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    date = datetime.date.today().isoformat()
    fname = f"raw_{date}.json"
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    print("Wrote", fname)
    return fname

if __name__ == "__main__":
    extract()
