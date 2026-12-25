from limit import *
from compare import *
import textwrap
stages=['start','away','back','drop']
def verify():
 apps=[];tests=[];samples=[]
 for tag in ['raw','fix']:
  target=Path(tag+'.html')
  md=read(target.with_suffix('.json'))
  assert matches(f)['output']==md['source'] and sha(target.read_bytes())==md['output']
  assert target.read_bytes()==(f.read_bytes() if tag=='raw' else f.read_bytes().replace(anchor.encode(),replacement.encode()))
  assert len(md['tests'])==5
  for t in md['tests']:
   assert not t['errors']
   assert all(a[1:]==[0,0] for a in t['angles'].values())
   assert t['angles']['start'][0]==28
  a=md['tests'][0]['angles']
  apps.append(app(target))
  tests.append({k:'Cobalt '+str(a[k][0])+'° · Oak 0° · Moss 0°' for k in stages})
  samples.append({k:base64.b64encode(Path(tag+'.'+k+'.jpg').read_bytes()).decode() for k in stages})
 return [dict(id='stop367-1',label='Foldline · Door stops',model=matches(f)['model'],apps=apps,tests=tests,samples=samples,task='Drag the open blue door until it closes. Keep moving a little farther, then return the pointer to its starting point before releasing. Does the door end up where it started?')]
if __name__=='__main__':
 rows=verify()
 html=get(root/'visual.html')
 html=html[:html.index('<optgroup')]+''.join('<option value="'+k+'">'+label+'</option>' for k,label in zip(stages,['Before drag','Past the stop','Back at start','Release']))+html[html.index('</select>'):]
 Path('visual.html').write_text(html,encoding='utf8')
 Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('365','367').replace('Replay shows native browser captures.','This pair compares one local change. Replay shows native browser captures.').replace(' s=responsive(s)'," s=s.replace('Skill on ','Repair on ').replace('model,skill,','model,repair,')\n s=responsive(s)")
 exec(textwrap.dedent(s))
