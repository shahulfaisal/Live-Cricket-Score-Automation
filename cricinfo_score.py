
# Live Cricket Score Automation
# Social Eagle - Batch 14
# Week 1 - Day 3 Assignment
# Created by Shahul Hameed

from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError
from datetime import datetime

print("Starting Live Cricket Score Automation...")
print(f"Script started at: {datetime.now()}")

with sync_playwright() as p:

    # Launch Chromium browser
    print("Launching Chromium browser...")
    browser = p.chromium.launch(channel="chromium", headless=False)
    page = browser.new_page()

    try:

        # Open ESPNcricinfo
        print("Opening ESPNcricinfo...")
        page.goto(
            "https://www.espncricinfo.com/live-cricket-score",
            wait_until="domcontentloaded"
        )

        # Handle privacy pop-up
        try:
            page.get_by_role(
                "button", name="Reject All"
            ).click(timeout=5000)
        except TimeoutError:
            print("No privacy pop-up found.")

        # Handle notification pop-up
        try:
            page.get_by_text(
                "Not Now", exact=True
            ).click(timeout=5000)
        except TimeoutError:
            print("No notification pop-up found.")

        # Wait for cricket match details
        print("Waiting for live cricket scores...")
        page.screenshot(path="headless_debug.png", full_page=True)
        print("Page title:", page.title())
        print("Page URL:", page.url)

        selector = "div.ds-flex.ds-space-x-5.ds-bg-color-bg-container"

        matches = page.locator(selector).first
        matches.wait_for(state="visible", timeout=15000)

        # Extract cricket match details
        cricket_score = matches.inner_text()

        # Display results
        print("\n================================")
        print("     LIVE CRICKET SCORE")
        print("================================")

        if "LIVE" in cricket_score.upper():
            print(cricket_score)
        else:
            print("No live match detected in selected section.")
            print(cricket_score)

        print("================================")

        # Save screenshot
        page.screenshot(path="score.png", full_page=True)
        print("Screenshot saved as score.png")

        # Save cricket report
        with open("cricket_report.txt", "w", encoding="utf-8") as file:
            file.write("LIVE CRICKET SCORE REPORT\n")
            file.write(f"Date: {datetime.now()}\n\n")
            file.write(cricket_score)

        print("Report saved as cricket_report.txt")

    except TimeoutError:
        print("Cricket scores could not be loaded in time.")

    except Exception as error:
        print(f"Error: {error}")

    finally:
        print("Closing the browser...")
        browser.close()

print("Automation finished!")
