from close_tabs import *
def collect(b,f,reverse):
 with application(b,f,1280) as (tab,errors):
  tabs=[]
  def page():
   p=tab()
   tabs.append(p)
   return p
  r=simultaneous(page,reverse)
  p=tabs[-1]
  r['storage']=p.evaluate('Object.entries(localStorage)')
  r['source']=hashlib.sha256(f.read_bytes()).hexdigest()
  r['errors']=errors
  assert r['storage'] and not errors
  return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for skill in sorted(out.glob('margin-*-r*-skill.html')):
   if not skill.with_suffix('.json').exists():continue
   for f in [skill.with_name(skill.name.replace('-skill','-control')),skill]:
    for rev in [False,True]:
     dest=here/(f.stem+('-reverse' if rev else '-forward')+'-snapshot.json')
     if dest.name.startswith('margin-sol-r1-'):continue
     if dest.exists():continue
     r=collect(b,f,rev)
     print(dest.name,r['overlap'],r['after_close'],r['in_local_storage'],flush=True)
     dest.write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf8')
  b.close()

