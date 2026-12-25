from navigation import *
def active(p):
 return p.evaluate("""()=>{let e=document.activeElement;return [e.tagName,e.getAttribute('role'),(e.getAttribute('aria-label')||'')+' '+(e.innerText||'').slice(0,100)]}""")
def run_order(tab,r,activate):
 p=setup(tab)
 original=coordinates(p)
 log=r['visits']=[]
 for j in range(29):
  p.keyboard.press('Tab')
  tag,role,label=active(p)
  log.append([tag,role,label])
  if tag not in ['INPUT','TEXTAREA','CANVAS','BODY'] and re.search('kiln',label,re.I):break
 else:
  r['reached']=False
  return
 r['reached']=True
 if activate:p.keyboard.press('Enter')
 p.wait_for_timeout(220)
 r['focusBefore']=active(p)
 start=p.evaluate('scrollY')
 now=r['after']=key(p,'ArrowRight')
 r['onlyDrum']=isolated(original,now) and now[1][0]>original[1][0]
 r['focusAfter']=active(p)
 r['noScroll']=start==p.evaluate('scrollY')
 if r['onlyDrum']:
  r['undo']=key(p,'Control+z')==original
  r['redo']=r['undo'] and key(p,'Control+Shift+z')==now
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if not f.with_suffix('.json').exists():continue
  matches(f)
  for activate,mode in enumerate(['tab','enter']):
   dest=f.with_suffix('.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:run_order(tab,r,activate)
    except Exception as ex:r['issue']=repr(ex)[:155]
    dest.write_text(json.dumps(r))
    print(dest.name,r.get('reached'),r.get('onlyDrum'),r.get('issue'),flush=True)
 b.close()
