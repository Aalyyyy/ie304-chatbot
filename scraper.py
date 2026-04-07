"""
Web scraper for METU-IE Summer Practice website.
Scrapes content from https://sp-ie.metu.edu.tr/en and its subpages.
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json
import time
import os

BASE_URL = "https://sp-ie.metu.edu.tr/en"
CACHE_FILE = "scraped_data.json"


def scrape_page(url: str, session: requests.Session) -> dict:
    """Scrape a single page and return title + text content."""
    try:
        resp = session.get(url, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Remove navigation, footer, scripts, styles
        for tag in soup(["nav", "footer", "script", "style", "header"]):
            tag.decompose()

        title = soup.title.string.strip() if soup.title else url
        # Get main content
        main = soup.find("main") or soup.find("article") or soup.find(id="content") or soup.body
        text = main.get_text(separator="\n", strip=True) if main else ""
        # Clean up excessive blank lines
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        text = "\n".join(lines)
        return {"url": url, "title": title, "content": text}
    except Exception as e:
        return {"url": url, "title": "", "content": "", "error": str(e)}


def get_internal_links(url: str, base_domain: str, session: requests.Session) -> list:
    """Get all internal links from a page."""
    try:
        resp = session.get(url, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        links = set()
        for a in soup.find_all("a", href=True):
            href = urljoin(url, a["href"])
            parsed = urlparse(href)
            # Only include same-domain links, no fragments, no files
            if (parsed.netloc == base_domain
                    and not href.endswith((".pdf", ".docx", ".zip", ".png", ".jpg"))
                    and "#" not in href):
                links.add(href.rstrip("/"))
        return list(links)
    except Exception:
        return []


def scrape_website(max_pages: int = 50) -> list:
    """Crawl the summer practice website and return list of page dicts."""
    session = requests.Session()
    session.headers["User-Agent"] = "Mozilla/5.0 (compatible; IE304Bot/1.0)"

    base_domain = urlparse(BASE_URL).netloc
    visited = set()
    to_visit = [BASE_URL]
    pages = []

    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)
        url = url.rstrip("/")
        if url in visited:
            continue
        visited.add(url)

        page = scrape_page(url, session)
        if page["content"]:
            pages.append(page)

        # Discover new links
        new_links = get_internal_links(url, base_domain, session)
        for link in new_links:
            if link not in visited and link not in to_visit:
                to_visit.append(link)

        time.sleep(0.3)  # Be polite

    return pages


def load_or_scrape(force_refresh: bool = False) -> list:
    """Load cached data or scrape fresh."""
    if not force_refresh and os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    pages = scrape_website()
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(pages, f, ensure_ascii=False, indent=2)
    return pages


def chunk_pages(pages: list, chunk_size: int = 800, overlap: int = 100) -> list:
    """Split page content into overlapping chunks for retrieval."""
    chunks = []
    for page in pages:
        content = page["content"]
        if not content:
            continue
        words = content.split()
        for i in range(0, len(words), chunk_size - overlap):
            chunk_words = words[i: i + chunk_size]
            chunk_text = " ".join(chunk_words)
            chunks.append({
                "url": page["url"],
                "title": page["title"],
                "text": chunk_text,
            })
    return chunks


if __name__ == "__main__":
    print("Scraping website...")
    pages = load_or_scrape(force_refresh=True)
    print(f"Scraped {len(pages)} pages")
    chunks = chunk_pages(pages)
    print(f"Created {len(chunks)} chunks")
