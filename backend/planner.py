import os, json
from dotenv import load_dotenv
from openai import OpenAI
from schema import BrowserAction

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You convert user instructions into browser actions.

Rules:
- Use valid CSS selectors
- Minimal steps
- Allowed actions only
- End with done
Return ONLY JSON list.
"""

def plan(prompt: str):
    res = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ]
    )

    actions = json.loads(res.choices[0].message.content)
    return [BrowserAction(**a) for a in actions]
