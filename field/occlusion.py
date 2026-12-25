from browser import *
script=Path('release/ux-instinct/scripts/occlusion.js').read_text(encoding='utf-8-sig')
out={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 for tag in ['original','frontend-release','frontend+vercel-release','final']:
  for w in [1360,390]:
   p=open_app(b,tag,w)
   p.goto(base)
   p.locator('tbody [role=checkbox]').first.click()
   p.wait_for_timeout(610)
   out[tag+str(w)]=p.evaluate(script)
   p.context.close()
 b.close()
print({k:len(a) for k,a in out.items()})
Path('occlusion.json').write_text(json.dumps(out,indent=2))
assert out['frontend-release1360'] and not out['final1360'] and not out['final390']
