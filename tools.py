from crewai_tools import SerperDevTool
from crewai.tools import tool
from playwright.sync_api import sync_playwright
import time
from bs4 import BeautifulSoup


search_tool = SerperDevTool()

@tool
def scrape_tool(url: str):
  """
  Use this when you need to read the content of a specific URL.
  return the content of the URL. In case the URL is not found or not available, return "No content found".
  Input is a `url` string.
  Output is a `content` string.
  """
  print(f"Scraping the URL: {url}")
  
  with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(url)
    time.sleep(5)
    html = page.content()
    browser.close()
    soup = BeautifulSoup(html, "html.parser")
    unwanted_tags = [
            "header",
            "footer",
            "nav",
            "aside",
            "script",
            "style",
            "noscript",
            "iframe",
            "form",
            "button",
            "input",
            "select",
            "textarea",
            "img",
            "svg",
            "canvas",
            "audio",
            "video",
            "embed",
            "object",
        ]
    
    for tag in soup.find_all(unwanted_tags):
      tag.decompose()
    
    content = soup.get_text(separator=" ")

    return content if content != "" else "No content"
