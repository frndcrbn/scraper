import asyncio
from playwright.async_api import async_playwright

BASE_URL = "https://researchga.tylerhost.net/CourtRecordsSearch/ui/search?q="

async def scrape():

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        context = await browser.new_context(
            storage_state="state.json"
        )

        page = await context.new_page()

        await page.goto(BASE_URL)

        await page.wait_for_timeout(5000)

        print("Search page loaded")

        # OPEN LOCATION FILTER
        await page.click("text=Location")

        await page.wait_for_timeout(2000)

        # SEARCH FOR FULTON
        await page.keyboard.type("FULTON")

        await page.wait_for_timeout(3000)

        print(await page.locator("body").inner_text())

        await page.pause()

asyncio.run(scrape())