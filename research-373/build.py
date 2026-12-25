from fault import *
from compare import *
import textwrap
md=meta
assert target.read_bytes()==fix(src.read_bytes())
other=base/'icons.html'
ref=out/'show2-astra-control.html'
raw=ref.read_bytes()
for icon in [b'plan',b'send']:
 a=b'<symbol id="'+icon+b'"'
 assert raw.count(a)==1
 raw=raw.replace(a,a.replace(icon,b'icon-'+icon)).replace(b'href="#'+icon+b'"',b'href="#icon-'+icon+b'"')
other.write_bytes(raw)
other.with_suffix('.json').write_text(json.dumps(dict(source=matches(ref)['output'],output=sha(raw))))
assert matches(ref)['model']==meta['model']
apps=[];tests=[];samples=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for idx,file in enumerate([other,target]):
  apps.append(app(file))
  group={}
  for w in [1280,390,320]:
   with application(b,file,w) as (tab,errors):
    p=tab();p.wait_for_timeout(970)
    group[str(w)]=base64.b64encode(p.screenshot(type='jpeg',quality=84)).decode()
    if w==1280:
     p.locator('button#viewPlan' if idx else 'button#plan').click()
     p.wait_for_timeout(1050)
     group['plan']=base64.b64encode(p.screenshot(type='jpeg',quality=84)).decode()
    assert not errors,errors
  samples.append(group)
  tests.append({k:'' for k in group})
 b.close()
rows=[dict(id='fold373-1',label='Foldline · Working pair',model=md['model'],apps=apps,tests=tests,samples=samples,task='Try opening the doors and adjusting angles in both views. Edit a fitting note and send a message. Both builds have naming fixes. Votes here are separate from the original benchmark.')]
html=get(root/'visual.html')
html=html[:html.index('<optgroup')]+''.join('<option value="'+k+'">'+label+'</option>' for k,label in [('1280','Desktop'),('plan','Plan view'),('390','Phone'),('320','Small phone')])+html[html.index('</select>'):]
Path('visual.html').write_text(html,encoding='utf8')
Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
s=get(root/'compare.py')
s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('370','373').replace('Round 373 · Foldline','Round 373 · Foldline repaired')
exec(textwrap.dedent(s))
