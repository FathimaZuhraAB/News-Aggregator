import requests
from bs4 import BeautifulSoup
import re

CATEGORY_RSS = {
    'All': 'https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en',
    'Technology': 'https://news.google.com/rss/search?q=technology&hl=en-IN&gl=IN&ceid=IN:en',
    'Politics': 'https://news.google.com/rss/search?q=politics&hl=en-IN&gl=IN&ceid=IN:en',
    'Health': 'https://news.google.com/rss/search?q=health&hl=en-IN&gl=IN&ceid=IN:en',
    'Sports': 'https://news.google.com/rss/search?q=sports&hl=en-IN&gl=IN&ceid=IN:en',
    'Education': 'https://news.google.com/rss/search?q=education&hl=en-IN&gl=IN&ceid=IN:en',
}

def clean_description(raw_html):
    """Remove HTML tags and clean extra text from description"""
    soup = BeautifulSoup(raw_html, 'html.parser')
    text = soup.get_text()
    # Optional: remove repeated title and source if needed
    cleaned = re.sub(r'- .*$', '', text).strip()
    return cleaned

def fetch_news(category='All', query=''):
    url = CATEGORY_RSS.get(category, CATEGORY_RSS['All'])

    if query:
        url = f"https://news.google.com/rss/search?q={query}+{category}&hl=en-IN&gl=IN&ceid=IN:en"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print("🔴 Failed to fetch:", e)
        return []

    soup = BeautifulSoup(response.content, 'xml')
    items = soup.find_all('item')
    
    articles = []
    for item in items:
        articles.append({
            'title': item.title.text,
            'url': item.link.text,
            'urlToImage': None,  # Still no image
            'description': clean_description(item.description.text),
        })
    return articles
