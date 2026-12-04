import re
from pathlib import Path

from bs4 import BeautifulSoup
from pypdf import PdfReader


def clean_text(text):
    text = re.sub(r"[ \t]+", " ", text)
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line]
    return "\n".join(lines)


def extract_html(path):
    html = Path(path).read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "nav", "header", "footer"]):
        tag.decompose()
    for tag in soup.select("[class*='cookie'], [id*='cookie']"):
        tag.decompose()
    return clean_text(soup.get_text("\n"))


def extract_pdf(path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return clean_text("\n".join(pages))


def extract_text(path):
    path = Path(path)
    if path.suffix.lower() == ".pdf":
        return extract_pdf(path)
    return extract_html(path)