from test import *
check=get(root/'layout.py').split('check=r"""')[1].split('"""')[0]
def exercise(p,name,r):
 p.wait_for_timeout(900)
 a=r['start']=coords(p,name)
 r['hit']=False
 for t in range(36):
  p.keyboard.press('Tab')
  if p.evaluate("""()=>{let e=document.activeElement;return !e.matches('body,input,textarea,select,[contenteditable]')&&/sculpture/i.test([e.innerText,e.title,e.getAttribute('aria-label')].join(' '))&&!/kiosk/i.test(e.innerText)}"""):
   r['hit']=True
   r['tabs']=t+1
   break
 if not r['hit']:
  r['pass']=False
  return
 r['tag']=p.evaluate('()=>document.activeElement.tagName')
 p.keyboard.press('Enter')
 r['selected']=coords(p,name)
 r['enterLayout']=p.evaluate(check)
 b=r['after']=press(p,name,'ArrowRight')
 r['arrowLayout']=p.evaluate(check)
 u=r['undo']=press(p,name,'Control+z')
 v=r['redo']=press(p,name,'Control+Shift+z')
 r['moved']=a==r['selected'] and change(a,b,1)
 r['pass']=r['moved'] and a==u and b==v
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if not f.with_suffix('.390').exists():continue
  for w in [1280,607,390]:
   dest=f.with_suffix('.tab'+str(w))
   if dest.exists():continue
   with application(b,f,w) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:exercise(tab(),f.stem,r)
    except Exception as e:r['issue']=repr(e)[:200]
    dest.write_text(json.dumps(r))
    print(f.stem,w,r.get('tabs'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
