#!/usr/bin/env python3

from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import time

def test_scrape(url: str):
    """Test scraping functionality"""
    print(f"Testing scrape for: {url}")
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            # Set user agent
            page.set_extra_http_headers({
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            
            print("Navigating to URL...")
            page.goto(url, timeout=30000)
            
            print("Waiting for content...")
            page.wait_for_timeout(3000)
            
            print("Getting page content...")
            html = page.content()
            browser.close()
            
            print("Parsing content...")
            soup = BeautifulSoup(html, "html.parser")
            
            # Remove unwanted tags
            for tag in soup.find_all(['script', 'style', 'nav', 'header', 'footer']):
                tag.decompose()
            
            content = soup.get_text(separator=" ", strip=True)
            content = ' '.join(content.split())
            
            print(f"✅ Success! Content length: {len(content)} characters")
            print(f"First 200 chars: {content[:200]}...")
            
            return content
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

if __name__ == "__main__":
    test_url = "https://www.cbsnews.com/news/mortgage-rates-lowest-level-in-almost-year-september-2025-questions-to-ask-now/"
    test_scrape(test_url)
