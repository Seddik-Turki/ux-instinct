"""Confirm what can be read through the UI after closing all tabs. Run separately from primary checks."""
from close_tabs import *
def inspect(tab,reverse):
 r=simultaneous(tab,reverse)
 p=tab().context.pages[0]
 def visible():
  e=edit(p)
  return [t in value(e) for t in ['Amber 236','Basil 574']]
 r['original']=visible()
 r['reachable']=list(r['original'])
 r['labels']=[]
 links=p.get_by_role('button',name=re.compile(r'conflict|recovered|copy|another version|alternate|resolve',re.I))
 if links.count() and not all(r['reachable']):
  link=links.first
  r['labels'].append(link.inner_text()[:100])
  link.click()
  p.wait_for_timeout(220)
  r['alternate']=visible()
  r['reachable']=[a or b for a,b in zip(r['original'],r['alternate'])]
 r['both_reachable']=all(r['reachable'])
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('margin-*-r*-skill.html')):
   for reverse in (False,True):
    dest=here/(f.stem+('-reverse' if reverse else '-forward')+'-accessible.json')
    if dest.name.startswith('margin-sol-r1-'):continue
    if dest.exists() or not f.with_suffix('.json').exists():continue
    with application(b,f,1280) as (tab,errors):
     try:r=inspect(tab,reverse)
     except Exception as e:r={'unclear':str(e)[:160]}
     r['errors']=errors
     print(f.stem,reverse,r.get('overlap'),r.get('reachable'),r.get('labels'),r.get('unclear',''),flush=True)
     dest.write_text(json.dumps(r,indent=2))
  b.close()
