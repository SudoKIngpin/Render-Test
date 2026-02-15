from playwright.sync_api import sync_playwright
import logging
from time import sleep

logging.basicConfig(filename="logs/run.log", level=logging.INFO)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://google.com")
    title = page.title()
    page.screenshot(path="logs/page.png")

    # sleep(5)


    print("Page Title:", title)
    logging.info(f"Title: {title}")
    print("WORKING PERFECTLY!\n")
    # browser.close()
