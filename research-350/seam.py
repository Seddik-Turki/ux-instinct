from rotate import *
from check import angles
def trial(p,f,r):
 n=f.stem;c=cfg[n]
 p.wait_for_timeout(630);top(p,n)
 start=view(p,n,'top',None)
 a=c['pivot'];g=c.get('grip') or start['blue']['grip']
 def readangles():
  v=p.evaluate("""()=>({degrees:(document.body.innerText.match(/[-−+]?\\d+(?:[.,]\\d+)?\\s*°/g)||[]),inputs:Array.from(document.querySelectorAll('input')).filter(e=>e.getClientRects().length).map(e=>[e.id,e.type,e.value])})""")
  return angles(f,v)
 p.mouse.move(*g);p.mouse.down()
 trace=[readangles()]
 for j in range(1,97):
  p.mouse.move(*stroke(a,g,j*4))
  p.wait_for_timeout(20)
  trace.append(readangles())
 p.mouse.up()
 r['trace']=trace
 steps=[signed(y[0]-x[0]) for x,y in zip(trace,trace[1:])]
 r['net']=sum(steps)
 r['worst']=max(map(abs,steps))
 r['fixed']=all(all(abs(signed(t[i]-trace[0][i]))<.55 for i in [1,2]) for t in trace)
 r['uniform']=all(abs(signed(t[0]-trace[0][0]-j*4*(1 if r['net']>0 else -1)))<=5 for j,t in enumerate(trace))
 r['seam']=[j for j,(x,y) in enumerate(zip(trace,trace[1:])) if abs(y[0]-x[0])>180]
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   if len(sys.argv)>1 and not any(x in n for x in sys.argv[1:]):continue
   f=out/(n+'.html')
   dest=f.with_suffix('.seam')
   if dest.exists() or c.get('broken') or not c.get('pivot'):continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:trial(tab(),f,r)
    except Exception as e:r['issue']=str(e)[:175] or type(e).__name__
    dest.write_text(json.dumps(r))
    print(n,{k:v for k,v in r.items() if k not in ('source','trace')},flush=True)
  b.close()
