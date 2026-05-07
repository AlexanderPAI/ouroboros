#!/usr/bin/env python3
import requests, csv, sys
from bs4 import BeautifulSoup

def fetch_news(url="https://govoritmoskva.ru/"):
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    # The site structure: looks like articles in <article> or <div class="post-item">
    items = soup.select("article, .post-item, .post-card, .news-item")
    rows = []
    for it in items:
        # find anchor
        a = it.find("a", href=True)
        if not a:
            continue
        title = a.get_text(strip=True)
        link = a["href"]
        # If relative link, make absolute
        if link.startswith('/'):
            link = "https://govoritmoskva.ru" + link
        rows.append((title, link))
    return rows

def main():
    rows = fetch_news()
    writer = csv.writer(sys.stdout)
    writer.writerow(["title", "link"])
    for title, link in rows:
        writer.writerow([title, link])

if __name__ == "__main__":
    main()
