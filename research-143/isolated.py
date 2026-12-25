from pathlib import Path
from html import escape
s=Path('native.py').read_text()
s=s.replace(" p.set_content(page.replace('ACTION',options[method]))",""" raw=page.replace('ACTION',options[method])
 child='<!doctype html>'+raw[raw.index('<form>'):]
 p.set_content(raw[:raw.index('<form>')]+'<iframe title="Compose message" srcdoc="'+escape(child,quote=True)+'"></iframe>')
 chat=p.frame_locator('iframe')""").replace("p.locator('#chat')","chat.locator('#chat')").replace("p.locator('button')","chat.locator('button')").replace("p.locator('output')","chat.locator('output')").replace("Path('results.json')","Path('isolated.json')")
exec(s)
