import requests
from bs4 import BeautifulSoup
import json
import csv

URL = "https://www.bbc.com/news"

def scrape_bbc():
    print("🌐 Fetching BBC News page...")
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(URL, headers=headers)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    # 1️⃣ 抓取 __NEXT_DATA__
    script_tag = soup.find("script", {"id": "__NEXT_DATA__"})
    if not script_tag:
        print("❌ Could not find __NEXT_DATA__ script.")
        return

    data = json.loads(script_tag.string)

    # 2️⃣ 定位到 sections
    page_data = data.get("props", {}).get("pageProps", {}).get("page", {})
    # 这里可能键名是 "news" 或 '@"news",'，我们用最通用的方式找：
    news_data = None
    for k, v in page_data.items():
        if "news" in k.lower():  # 模糊匹配
            news_data = v
            break

    if not news_data:
        print("❌ Could not find 'news' key inside page data.")
        return

    sections = news_data.get("sections", [])
    articles = []

    # 3️⃣ 遍历 sections → content
    for section in sections:
        contents = section.get("content", [])
        for item in contents:
            title = item.get("title")
            href = item.get("href")
            desc = item.get("description")
            img = (
                item.get("image", {})
                    .get("model", {})
                    .get("blocks", {})
                    .get("src")
            )

            if title and href:
                if href.startswith("/"):
                    href = "https://www.bbc.com" + href
                articles.append({
                    "title": title,
                    "url": href,
                    "description": desc or "",
                    "image": img or ""
                })

    # 4️⃣ 保存 CSV
    print(f"✅ Found {len(articles)} articles.")
    with open("bbc_news.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "url", "description", "image"])
        writer.writeheader()
        writer.writerows(articles)

    print("📁 Saved to bbc_news.csv")

if __name__ == "__main__":
    scrape_bbc()
