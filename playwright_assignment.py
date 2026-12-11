from playwright.sync_api import sync_playwright
from datetime import datetime

#Scrap from cricbuzz.com
#Chromium -> cricbuzz.com -> Live Scores -> Choose any live match -> go to the scorecard  -> screenshot
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/",wait_until="domcontentloaded")
    # page.click("text=Accept All")
    # page.wait_for_load_state("networkidle")    
    page.click("text=Matches")
    page.wait_for_load_state("networkidle")
    page.click("text=Live")
    page.wait_for_load_state("networkidle")
    page.click("text=Live Score")
    page.wait_for_load_state("networkidle")
    page.click("text=Scorecard")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="playwright_screenshot.png")
    browser.close()