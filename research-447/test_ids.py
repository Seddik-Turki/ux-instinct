from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-442'))
from check import *
f=out/'show2-astra-control.html'
raw=f.read_bytes()
assert sha(raw)==read(root/'blocked.json')['source']
cases=['original','prefixed']
def prepare(case):
 s=raw
 if case=='prefixed':
  for key in ['history','chat','send']:
   for prefix in ['<symbol id="','href="#','icon("']:
    a=(prefix+key+'"').encode()
    s=s.replace(a,(prefix+'glyph-'+key+'"').encode())
 path=base/(case+'.html')
 if not path.exists():path.write_bytes(s)
 assert path.read_bytes()==s
 path.with_suffix('.json').write_text(json.dumps(dict(output=sha(s))))
 return path
def test(b,case,width):
 f=prepare(case)
 file=base/(case+str(width)+'.json')
 if file.exists():return
 with application(b,f,width) as (tab,errors):
  p=tab();p.wait_for_timeout(850);p.set_default_timeout(4500)
  r=dict(source=sha(f.read_bytes()),errors=errors,steps={})
  def snap(step):
   p.wait_for_timeout(520)
   r['steps'][step]=dict(image=sha(p.screenshot(path=file.with_suffix('.'+step+'.jpg'),quality=78)),chat=p.locator('#messageInput').is_visible(),history=p.locator('#versionList').is_visible(),count=p.locator('#messages').text_content().count('Probe 57'))
  snap('start')
  p.click('button#history');snap('history')
  if p.locator('#versionList').is_visible():p.keyboard.press('Escape');p.wait_for_timeout(400)
  p.click('[data-tab=chat]');snap('chat')
  if p.locator('#messageInput').is_visible():
   p.locator('#messageInput').fill('Probe 57')
   p.click('button#send')
  snap('send')
  assert not errors
  print(case,width,[(s['history'],s['chat'],s['count']) for s in r['steps'].values()],flush=True)
  file.write_text(json.dumps(r,indent=2))
if __name__=='__main__':
 with browser() as b:
  for w in [1280,390,680]:
   for c in cases:test(b,c,w)
