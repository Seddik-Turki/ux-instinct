from trial import *
from compare import *
import textwrap
steps=['start','grab','turn','drop']
def verify():
 rows=[]
 for model,point,title,task in [
 ('astra','522','Orbit and tilt','Orbit until the axles look horizontal. Grab the blue slat near its center, drag upward, then return to the same spot.'),
 ('sol','1120','Resize while dragging','From End view, turn the blue slat. Resize during the drag, then move two pixels. Use Replay tests for an exact comparison.')]:
  apps=[];tests=[];samples=[]
  for variant in ['raw','fix']:
   f=Path(('fresh-' if model=='sol' else '')+model+'-'+variant+'.html')
   v=read(f.with_suffix('.json'))
   orig=out/('show1-'+model+'-nudge.html')
   assert not v['errors'] and sha(f.read_bytes())==v['output'] and matches(orig)['output']==v['source']
   s=get(orig)
   if variant=='fix':
    for a,b in cases[model]:s=s.replace(a,b)
   assert s==get(f)
   for k in [x for x in v if x.isnumeric() or x=='cancel']:
    d=v[k];start=d['start']
    assert all(z[1:]==start[1:] for z in d.values())
    if k=='cancel' or model=='astra':assert d['drop']==start
    if model=='sol' and k!='cancel':assert d['undo']==start and d['redo']==d['drop']
   apps.append(app(f))
   samples.append({k:base64.b64encode(Path(f.stem+'.'+k+'.jpg').read_bytes()).decode() for k in steps})
   tests.append({k:'Cobalt '+str(int(v[point][k][0]))+'° · Terracotta '+str(int(v[point][k][1]))+'° · Sage '+str(int(v[point][k][2]))+'°' for k in steps})
  rows.append(dict(id='turn363-'+model,label='Helio · '+title,model=v['model'],apps=apps,samples=samples,tests=tests,task=task))
 return rows
if __name__=='__main__':
 rows=verify()
 html=get(root/'visual.html')
 html=html[:html.index('<optgroup')]+''.join('<option value="'+k+'">'+label+'</option>' for k,label in zip(steps,['Initial view','Before movement','After movement','Release']))+html[html.index('</select>'):]
 Path('visual.html').write_text(html,encoding='utf8')
 Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('359','363').replace('Replay shows native browser captures.','These are controlled repairs of two existing builds. Replay shows native browser captures.').replace(' s=responsive(s)'," s=s.replace('Skill on ','Repair on ').replace('model,skill,','model,repair,')\n s=responsive(s)")
 exec(textwrap.dedent(s))

