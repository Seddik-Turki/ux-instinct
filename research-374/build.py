from repair import *
from compare import *
import textwrap
assert target.read_bytes()==fix()
other=src
apps=[];tests=[];samples=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for idx,file in enumerate([other,target]):
  if not idx:
   with application(b,file,1280) as (tab,errors):
    p=tab();p.wait_for_timeout(700)
    field(p,n,'chat').fill('Can we move the oak handle?')
    p.wait_for_timeout(680)
    store=[x for x in saved(p) if '.draft.chat.' in x[0]]
    assert len(store)==1 and not errors
    Path('seed.json').write_text(json.dumps(store))
  a='const m=new Map(__SAVED__)'
  assert a in app(file)
  apps.append(app(file).replace(a,'const m=new Map([...'+json.dumps(store)+', ...__SAVED__])',1))
  group={}
  for w in [1280,390,320]:
   with application(b,file,w) as (tab,errors):
    p=tab();p.wait_for_timeout(970)
    group[str(w)]=base64.b64encode(p.screenshot(type='jpeg',quality=84)).decode()
    if w==1280:
     p.locator('#plan').click()
     p.wait_for_timeout(1050)
     group['plan']=base64.b64encode(p.screenshot(type='jpeg',quality=84)).decode()
    assert not errors,errors
  group['posted']=base64.b64encode(Path(file.stem+'-send.jpg').read_bytes()).decode()
  samples.append(group)
  tests.append({k:'' for k in group})
 b.close()
rows=[dict(id='fold374-1',label='Foldline · Restored messages',model=md['model'],apps=apps,tests=tests,samples=samples,task='Send the restored message unchanged. Did it leave the composer and appear exactly once? Both sides use the same build. One has a local repair. Votes here are separate.')]
html=get(root/'visual.html')
html=html[:html.index('<optgroup')]+''.join('<option value="'+k+'">'+label+'</option>' for k,label in [('1280','Desktop'),('posted','After sending a restored draft'),('plan','Plan view'),('390','Phone'),('320','Small phone')])+html[html.index('</select>'):]
Path('visual.html').write_text(html,encoding='utf8')
Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
s=get(root/'compare.py')
s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('370','374').replace('Round 374 · Foldline','Round 374 · Restored drafts')
s=s.replace(' s=responsive(s)'," s=s.replace('Skill on ','Repair on ')\n s=responsive(s)")
exec(textwrap.dedent(s))
