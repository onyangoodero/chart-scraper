from playwright.sync_api import sync_playwright

def run(playwright):
    # Launch the browser. We're using Chromium here.
    browser = playwright.chromium.launch(headless=False) # headless=False lets us see the browser.
    context = browser.new_context()
    page = context.new_page()

    # The URL of the page with the chart.
    url = "https://app.eobroker.com/plot/pm.25.4.2/"

    print(f"Navigating to {url}...")
    print("Please open Developer Tools (F12) in the browser and look at the 'Network' tab.")
    print("Look for Fetch/XHR or WS (WebSocket) requests that seem to be loading the chart data.")
    print("Press Ctrl+C in this terminal when you have found the data URL.")

    page.goto(url)

    # This will keep the script running until you manually stop it with Ctrl+C.
    # This gives you time to inspect the network traffic in the browser.
    try:
        page.wait_for_timeout(3600 * 1000) # Wait for an hour, or until stopped.
    except KeyboardInterrupt:
        print("\nScript stopped by user.")

    # Clean up.
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)