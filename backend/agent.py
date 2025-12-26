from planner import plan
from browser import BrowserController

async def run_agent(prompt: str):
    browser = BrowserController()
    await browser.start(headless=False)

    actions = plan(prompt)
    extracted = []

    for action in actions:
        result = await browser.execute(action)
        if isinstance(result, str) and result != "done":
            extracted.append(result)
        if result == "done":
            break

    await browser.stop()
    return extracted
