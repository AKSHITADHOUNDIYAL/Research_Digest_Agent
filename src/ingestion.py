import requests
from bs4 import BeautifulSoup
import os


def fetch_url_content(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript"]):
            tag.extract()

        text = soup.get_text(separator=" ", strip=True)

        title = soup.title.string.strip() if soup.title and soup.title.string else "No Title"

        return {
            "source": url,
            "title": title,
            "text": text,
            "length": len(text)
        }

    except Exception as e:
        print(f"[ERROR] Failed to fetch URL: {url} | {e}")
        return None


def read_local_file(file_path):
    # Read and clean text from a local file
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        if file_path.endswith(".html"):
            soup = BeautifulSoup(content, "html.parser")

            for tag in soup(["script", "style", "noscript"]):
                tag.extract()

            text = soup.get_text(separator=" ", strip=True)
            title = soup.title.string.strip() if soup.title and soup.title.string else os.path.basename(file_path)

        else:
            text = content.strip()
            title = os.path.basename(file_path)

        return {
            "source": file_path,
            "title": title,
            "text": text,
            "length": len(text)
        }

    except Exception as e:
        print(f"[ERROR] Failed to read file: {file_path} | {e}")
        return None


def ingest_sources(urls=None, folder_path=None):
    # Accepts: list of URLs , Returns: list of cleaned documents
    documents = []

    # Handle URLs
    if urls:
        for url in urls:
            doc = fetch_url_content(url)
            if doc and doc["length"] > 50:  
                documents.append(doc)

    # Handle local files
    if folder_path and os.path.exists(folder_path):
        for file_name in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file_name)

            if os.path.isfile(file_path):
                doc = read_local_file(file_path)
                if doc and doc["length"] > 50:
                    documents.append(doc)

    # Remove duplicate sources
    unique_docs = []
    seen_sources = set()

    for doc in documents:
        if doc["source"] not in seen_sources:
            unique_docs.append(doc)
            seen_sources.add(doc["source"])

    return unique_docs