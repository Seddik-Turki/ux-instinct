from pathlib import Path
s=Path('live.py').read_text()
s=s.replace('for w in [1280,390]:','for w in [1280]:').replace('for i in range(4):','for attempt in range(6):\n   i=1\n   if attempt:p.reload()').replace("   p.click('summary')","   if not p.locator('details').first.evaluate('e=>e.open'):p.click('summary')").replace("Path('live'+sys.argv[1]+'.json')","Path('followup.json')").replace(" label.click()", """ label.evaluate("e=>{window.events=[]; addEventListener('keydown',k=>events.push([k.key,k.target===e,document.hasFocus()]),true)}")
 label.click()
 focused=label.evaluate("e=>e===document.activeElement && document.hasFocus()")""").replace('after=after,right=',"""after=after,first=first,focused=focused,events=label.evaluate('()=>events'),right=""")
exec(s)
