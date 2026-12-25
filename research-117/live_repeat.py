from pathlib import Path
src=Path('live.py').read_text().replace('for w in [1280,390]:','for w in [1280]:').replace('for i in range(4):','for i in [3]*6:').replace("   p.select_option", "   p.click('#reset')\n   p.select_option").replace("   p.click('summary')","   if not p.locator('details').first.evaluate('e=>e.open'):p.click('summary')").replace("   p.click('#behavior button:last-child')","   p.click('#behavior button:last-child')").replace("Path('live'+sys.argv[1]+'.json')","Path('liveReplay.json')").replace('after=after,right=',"after=after,first=first,right=")
exec(src)
