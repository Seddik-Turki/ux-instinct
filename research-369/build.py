from repair import *
from compare import *
import textwrap
v=read(target.with_suffix('.json'))
assert not v['errors'] and v['posted'] and v['sent'] and v['notes']
assert target.read_bytes()==s.replace(old,new).replace(b'finish.color, finish.edge, finish.edge',b'finish.color, transform, finish.edge')
other=out/'show2-sol-nudge.html'
assert matches(other)['model']==md['model']
apps=[];tests=[];samples=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for idx,file in enumerate([target,other]):
  apps.append(app(file))
  group={}
  for w in [1280,390,320]:
   with application(b,file,w) as (tab,errors):
    p=tab();p.wait_for_timeout(970)
    group[str(w)]=base64.b64encode(p.screenshot(type='jpeg',quality=84)).decode()
    if w==1280:
     p.get_by_role('button',name=re.compile('^Plan')).first.click()
     p.wait_for_timeout(1050)
     group['plan']=base64.b64encode(p.screenshot(type='jpeg',quality=84)).decode()
    assert not errors,errors
  samples.append(group)
  tests.append({k:'' for k in group})
 b.close()
rows=[dict(id='fold369-1',label='Foldline · Working pair',model=md['model'],apps=apps,tests=tests,samples=samples,task='Try opening the doors and adjusting angles in both views. Edit a fitting note and send a message. One build has a startup repair. Votes here are separate from the original benchmark.')]
html=get(root/'visual.html')
html=html[:html.index('<optgroup')]+''.join('<option value="'+k+'">'+label+'</option>' for k,label in [('1280','Desktop'),('plan','Plan view'),('390','Phone'),('320','Small phone')])+html[html.index('</select>'):]
Path('visual.html').write_text(html,encoding='utf8')
Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
s=get(root/'compare.py')
s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('365','369').replace('Round 369 · Foldline','Round 369 · Foldline repaired')
exec(textwrap.dedent(s))
