from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="msedge")
 page=b.new_page(viewport=dict(width=1190,height=936))
 page.on('pageerror',lambda e:print(e))
 page.goto((root/'Compare.html').as_uri())
 for i in range(4):
  page.locator('nav button').nth(i).click(timeout=2000)
  page.screenshot(path=root/f'{i}.png',full_page=True)
 b.close()
