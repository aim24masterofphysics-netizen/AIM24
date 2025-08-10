#!/usr/bin/env python3
"""fetcher.py
- Read feeds from _data/feeds.yml
- Fetch newest items (RSS)
- Fetch NASA APOD image (requires NASA_API_KEY env var)
- Save posts as Markdown in _posts/ with frontmatter
- Save images to assets/images/
"""
import os, sys, time, hashlib, frontmatter, yaml, requests, feedparser
from datetime import datetime
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.abspath(__file__))

def load_feeds():
    path = os.path.join(ROOT, "_data", "feeds.yml")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data.get("feeds", [])

def slugify(s):
    return ''.join(c if c.isalnum() else '-' for c in s).strip('-').lower()

def write_post(title, date, content, tags=None, source=None):
    date_str = date.strftime("%Y-%m-%d")
    slug = slugify(title)[:60]
    filename = f"{date_str}-{slug}.md"
    outdir = os.path.join(ROOT, "_posts")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, filename)
    metadata = {
        "layout": "post",
        "title": title,
        "date": date.isoformat(),
        "categories": "news",
    }
    if tags:
        metadata["tags"] = tags
    if source:
        metadata["source"] = source
    post = frontmatter.Post(content, **metadata)
    with open(path, "w", encoding="utf-8") as f:
        f.write(frontmatter.dumps(post))
    print("WROTE:", path)
    return path

def fetch_rss():
    feeds = load_feeds()
    for url in feeds:
        print("Fetching feed:", url)
        try:
            d = feedparser.parse(url)
            for entry in d.entries[:8]:
                title = entry.get("title", "No title")
                summary = entry.get("summary", "") or entry.get("description", "")
                # Try to get published date
                if 'published_parsed' in entry and entry.published_parsed:
                    dt = datetime.fromtimestamp(time.mktime(entry.published_parsed))
                else:
                    dt = datetime.utcnow()
                content = f"Source: {url}\n\n{summary}"
                write_post(title, dt, content, tags=["news"], source=url)
        except Exception as e:
            print("Feed error:", e)

def fetch_nasa_apod():
    key = os.environ.get("NASA_API_KEY", "").strip()
    if not key:
        print("NASA_API_KEY not set — skipping NASA APOD.")
        return
    print("Fetching NASA APOD")
    url = f"https://api.nasa.gov/planetary/apod?api_key={key}"
    try:
        r = requests.get(url, timeout=20)
        r.raise_for_status()
        data = r.json()
        hdurl = data.get("hdurl") or data.get("url")
        title = data.get("title","NASA APOD")
        date = datetime.strptime(data.get("date"), "%Y-%m-%d")
        # download image
        if hdurl:
            img_resp = requests.get(hdurl, timeout=30)
            img_resp.raise_for_status()
            img_bytes = img_resp.content
            name = os.path.basename(hdurl.split('?')[0])
            imgdir = os.path.join(ROOT, "assets", "images")
            os.makedirs(imgdir, exist_ok=True)
            imgpath = os.path.join(imgdir, name)
            with open(imgpath, "wb") as f:
                f.write(img_bytes)
            content = f"![{title}](/assets/images/{name})\n\n{data.get('explanation','')}"
            write_post(f"APOD: {title}", date, content, tags=["wallpaper","apod"], source="NASA APOD")
    except Exception as e:
        print("NASA APOD error:", e)

def main():
    print("Starting fetcher...")
    fetch_rss()
    fetch_nasa_apod()
    print("Done.")

if __name__ == '__main__':
    main()
