import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def scenario(tab,f,r,mode):
 p=setup(tab)
 x,y=points(f)
 if mode=='tab':
  other=p.context.new_page()
  p.bring_to_front()
 else:
  p.evaluate("""()=>{const e=document.createElement('iframe');e.id='outside';e.style='position:fixed;width:1px;height:1px;left:0;top:0;border:none';document.body.append(e)}""")
 p.evaluate("""()=>{window.__uxFocus146=[];for(let type of ['blur','focus','visibilitychange','pointerup','lostpointercapture'])window.addEventListener(type,e=>window.__uxFocus146.push([type,e.isTrusted,document.hasFocus(),document.visibilityState]))}""")
 a=r['start']=coordinates(p)
 move(p,x,y,-38,15)
 c=r['held']=coordinates(p)
 if mode=='tab':other.bring_to_front()
 else:p.evaluate("document.querySelector('#outside').contentWindow.focus()")
 p.wait_for_timeout(260)
 r['away']=coordinates(p)
 if mode=='tab':p.bring_to_front()
 else:p.locator('canvas').first.evaluate('e=>{window.focus(); e.focus()}')
 p.wait_for_timeout(250)
 r['back']=coordinates(p)
 p.mouse.move(x-70,y+28,steps=6)
 r['moved']=coordinates(p)
 p.mouse.up()
 r['released']=coordinates(p)
 r['trace']=p.evaluate('window.__uxFocus146')
 r['valid']=isolated(a,c) and any(t[0]=='blur' and t[1] for t in r['trace'])
 r['cancelled']=all(r[k]==a for k in ['away','back','moved','released'])
 p.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if 'prior' in f.stem or (len(sys.argv)>1 and sys.argv[1] not in f.stem):continue
  matches(f)
  for mode in ['tab','frame']:
   dst=Path(f.stem+'.'+mode+'.json')
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(mode=mode,errors=errors,sha=sha(f.read_bytes()))
    try:scenario(tab,f,r,mode)
    except Exception as e:r['issue']=repr(e)[:160]
    dst.write_text(json.dumps(r))
    print(f.stem,mode,r.get('valid'),r.get('cancelled'),r.get('trace'),r.get('issue'),flush=True)
 b.close()

