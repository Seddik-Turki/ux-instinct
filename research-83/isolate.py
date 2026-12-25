from probe import *
def restore(b,f,pairs):
 with application(b,f,1280) as (tab,errors):
  p=tab()
  # Make a clean context for every snapshot. Seed immediately before app startup.
  p.add_init_script(script="if(location.origin==='https://trial.invalid'){localStorage.clear(); for(const [k,v] of "+json.dumps(pairs)+") localStorage.setItem(k,v);window.__seed=Object.entries(localStorage)}")
  p.reload()
  p.wait_for_timeout(420)
  assert sorted(p.evaluate('window.__seed'))==sorted(pairs)
  result=field(p).input_value()
  assert not errors
  return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for k,m,a in plan:
  f=out/f'{k}-{m.split("-")[-1]}-{a}.html'
  dest=f.with_suffix('.restored')
  if dest.exists():continue
  deadline=time.monotonic()+400
  while not f.with_suffix('.ime').exists():
   if time.monotonic()>deadline:raise TimeoutError
   time.sleep(2)
  matches(f)
  r=read(f.with_suffix('.ime'))
  assert not r.get('review') and not r['errors']
  for key,target in [('base','before'),('during','before'),('pairs','confirmed')]:
   s=restore(b,f,r[key])
   r[key+'Text']=s
   r[key+'Intact']=s==r[target]
  dest.write_text(json.dumps(r))
  print(f.stem,[r[key+'Intact'] for key in ('base','during','pairs')],flush=True)
 b.close()
