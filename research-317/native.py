from repair import *
s=get(lab.parent/'research-316/stale.py')
s=s[s.index('def trial('):s.index('with sync_playwright()')]
s=s.replace("r['return']", "r['return']")
s=s.replace("r['other']=value(field(b,n,k))", """r['other']=value(field(b,n,k))
 r['focusA']=field(a,n,k).evaluate("e=>[document.hasFocus(),document.activeElement===e]")
 r['focusB']=field(b,n,k).evaluate("e=>[document.hasFocus(),document.activeElement===e]")""")
s=s.replace("r['fresh']=value(field(p,n,k))","""r['fresh']=value(field(p,n,k))
 r['savedNewer']=newer.strip() in json.dumps(saved(p))
 if r['fresh']!=expected:
  step=dict(target=newer)
  recover(p,n,k,step)
  r['alternative']=step.get('selected')==expected
  r['choice']=step.get('method')""")
exec(s)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  for f in [app,patch]:
   with application(b,f,w) as (tab,errors):
    r=dict(source=sha(f.read_bytes()),errors=errors,width=w)
    trial(tab,name,'note',r)
    (lab/(f.stem+'.'+str(w)+'.json')).write_text(json.dumps(r))
    print(f.stem,w,*[r.get(k) for k in ['focusA','focusB','stable','durable','savedNewer','alternative','ok']],flush=True)
 b.close()
