import requests
from bs4 import BeautifulSoup
import json

URL = "https://www.bbc.com/news"

print("🌐 Fetching BBC News page...")
headers = {"User-Agent": "Mozilla/5.0"}
resp = requests.get(URL, headers=headers)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

# 找 JSON
script_tag = soup.find("script", {"id": "__NEXT_DATA__"})
if not script_tag:
    print("❌ Could not find __NEXT_DATA__ script.")
    exit()

data = json.loads(script_tag.string)

# 🔍 打印顶层结构
print("\n📊 JSON 顶层键:")
for key in data.keys():
    print(" -", key)

print("\n📊 props 层:")
for key in data.get("props", {}).keys():
    print(" -", key)

print("\n📊 pageProps 层:")
for key in data.get("props", {}).get("pageProps", {}).keys():
    print(" -", key)

# 可选：打印前500字符看看结构
print("\n📄 pageProps JSON preview:")
print(json.dumps(data.get("props", {}).get("pageProps", {}), indent=2)[:1000])
