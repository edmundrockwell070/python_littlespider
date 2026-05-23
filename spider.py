import requests
from bs4 import BeautifulSoup
from db import insert_book


def fetch_and_store_books():
    """从 Open Library 搜索 API 获取编程类图书并存入数据库。

    BeautifulSoup 用于清洗简介中的 HTML 标签（Open Library 的部分简介
    包含 <i>、<b> 等标记）。


    """
    url = "https://openlibrary.org/search.json?q=subject:programming&limit=15"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=15)
    data = response.json()

    for doc in data.get("docs", []):
        title = doc.get("title", "Unknown Title")

        # Open Library 部分 work 的标题仅存语言名（如 "C++"、"Java"），过滤掉
        if len(title) <= 5:
            continue

        author = doc.get("author_name", ["Unknown Author"])[0]
        subjects = doc.get("subject", [])
        tag = subjects[0] if subjects else "General"

        # 简介可能包含 HTML 标签，用 BeautifulSoup 清洗
        raw = doc.get("description") or doc.get("first_sentence", "")
        if isinstance(raw, dict):
            raw = raw.get("value", "")
        summary = BeautifulSoup(str(raw), "html.parser").get_text(strip=True)
        if not summary:
            summary = f"First published in {doc.get('first_publish_year', 'N/A')}."

        insert_book(title, author, tag, summary)


if __name__ == "__main__":
    fetch_and_store_books()
