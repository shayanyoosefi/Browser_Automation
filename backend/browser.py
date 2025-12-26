from playwright.async_api import async_playwright

class BrowserController:
    async def start(self, headless=False):
        self.pw = await async_playwright().start()
        self.browser = await self.pw.chromium.launch(headless=headless)
        self.page = await self.browser.new_page()

    async def stop(self):
        await self.browser.close()
        await self.pw.stop()

    async def execute(self, action):
        if action.action == "goto":
            await self.page.goto(action.url)

        elif action.action == "click":
            await self.page.click(action.selector)

        elif action.action == "type":
            await self.page.fill(action.selector, action.text)

        elif action.action == "wait":
            await self.page.wait_for_timeout(action.seconds * 1000)

        elif action.action == "scroll":
            await self.page.mouse.wheel(0, 2000)

        elif action.action == "extract_text":
            text = await self.page.inner_text(action.selector)
            return text

        elif action.action == "done":
            return "done"
