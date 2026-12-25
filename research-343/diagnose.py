from common import *
f=out/'show2-sol-nudge.html'
d=Path('diagnostic');d.mkdir(exist_ok=True)
s=get(f).replace('} catch {\n    renderer = null;','} catch (exception) {\n      window.startup=String(exception.stack||exception);renderer = null;')
dest=d/f.name
dest.write_text(s,encoding='utf8')
dest.with_suffix('.json').write_text(json.dumps(dict(output=sha(dest.read_bytes()))))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,dest,1280) as (tab,errors):
  p=tab()
  print(p.evaluate('window.startup'),errors)
 b.close()
