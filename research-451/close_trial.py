import sys,pathlib,time
base=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-442'))
from check import *
folder=base/'records';folder.mkdir(exist_ok=True)
timings={'now':0,'later':1200}
def test(b,n,k,mode,i):
 f=out/(n+'.html')
 path=folder/f'{n}.{k}.{mode}.{i}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'],app=n,field=k,mode=mode,run=i,events=[])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.wait_for_timeout(700);p.set_default_timeout(5000)
   t=show(p,n,k);t.wait_for(state='visible')
   return p,t
  def snap(name):
   r[name]=dict(image=sha(p.screenshot(path=path.with_suffix('.'+name+'.jpg'),quality=74)),text=val(t))
  try:
   p,t=visit()
   t.click();t.press('Control+Home');p.keyboard.insert_text('Base 81. ');p.wait_for_timeout(850)
   snap('before')
   assert 'Base 81.' in val(t)
   t.press('Control+Home')
   p.on('console',lambda m:r['events'].append(json.loads(m.text[6:])) if m.text.startswith('CLOSE:') else None)
   t.evaluate("""el=>el.addEventListener('input',e=>console.log('CLOSE:'+JSON.stringify({trusted:e.isTrusted,data:e.data,value:(el.value??el.innerText).slice(0,48)})),{capture:true,once:true})""")
   start=time.perf_counter()
   p.keyboard.insert_text('Final 92. ')
   returned=time.perf_counter()
   if timings[mode]:p.wait_for_timeout(timings[mode])
   request=time.perf_counter()
   p.close()
   closed=time.perf_counter()
   r.update(inputMs=round((returned-start)*1000,3),waitMs=round((request-returned)*1000,3),totalMs=round((closed-start)*1000,3))
   for label in ['first','second']:
    p,t=visit();p.wait_for_timeout(490);snap(label);p.close()
   assert any(e['trusted'] and e['value'].startswith('Final 92. Base 81.') for e in r['events']),r['events']
   assert not errors
  except Exception as e:r['issue']=str(e)[:260] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,k,mode,i,r.get('issue') or (r['waitMs'],[r[j]['text'][:19] for j in ['first','second']]),flush=True)
if __name__=='__main__':
 with browser() as b:
  for i in [1,2]:
   for n in sys.argv[1:] or cfg:
    for k in ['label','chat']:
     if k=='chat' and cfg[n].get('blockedChat'):continue
     for mode in (list(timings) if i==1 else list(timings)[::-1]):test(b,n,k,mode,i)
