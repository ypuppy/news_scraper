from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import time

# 启动浏览器并访问主页面
driver = webdriver.Chrome()
driver.get("https://www.bbc.com/news")

#  等待 iframe 加载
WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.TAG_NAME, "iframe"))
)

#  打印所有 iframe 的 src
iframes = driver.find_elements(By.TAG_NAME, "iframe")
iframe_url = None
print("✅ 找到 iframe 数量:", len(iframes))

for i, frame in enumerate(iframes):
    src = frame.get_attribute("src")
    print(f"[iframe {i}] src = {src}")
    if src and "news" in src:
        iframe_url = src

if not iframe_url:
    print("❌ 没有找到含有 'news' 的 iframe URL，请检查结构。")
    driver.quit()
    exit()

print("✅ 找到新闻 iframe URL:", iframe_url)

#  直接访问这个 iframe 的真实地址
driver.get(iframe_url)

#  等待页面加载（可调整时间）
time.sleep(5)

#  尝试提取新闻标题（根据真实结构可能需要调整 CSS）
articles = driver.find_elements(By.CSS_SELECTOR, "a[href*='/news/']")

# 如果找不到任何 <a>，用更宽松的选择器
if len(articles) == 0:
    print("⚠️ 没有找到 <a> 元素，尝试更宽的选择器...")
    articles = driver.find_elements(By.CSS_SELECTOR, "*")

# 打印前 20 条内容看看结构
print("✅ 找到元素数量:", len(articles))
for a in articles[:20]:
    text = a.text.strip()
    href = a.get_attribute("href")
    if text:
        print("标题:", text, "| 链接:", href)

# 保存到 CSV
with open("bbc_news.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Link"])
    for a in articles:
        title = a.text.strip()
        link = a.get_attribute("href")
        if title:
            writer.writerow([title, link])

print(f"✅ 抓取完成，共 {len(articles)} 条新闻，已保存到 bbc_news.csv")

driver.quit()
