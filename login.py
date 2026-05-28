import asyncio
from playwright.async_api import async_playwright

BASE_URL = "https://researchga.tylerhost.net/CourtRecordsSearch/ui/home"

async def login():

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=False
        )

        context = await browser.new_context()

        page = await context.new_page()

        await page.goto(BASE_URL)

        print("Please login manually...")

        input("Press ENTER after login is complete...")

        await context.storage_state(path="state.json")

        print("Session saved!")

        await browser.close()

asyncio.run(login())