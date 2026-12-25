from probe import *
def run_trial(tab,f,r,ownerFirst):
 p=setup(tab)
 x,y=points(f)
 u,v=read(f.with_suffix('.1280'))['points'][1][:2]
 p.evaluate("""()=>{window.__ux114Touch=[];for(let k of ['pointerdown','pointermove','pointercancel','pointerup','lostpointercapture'])addEventListener(k,e=>window.__ux114Touch.push([k,e.pointerId,e.clientX,e.clientY,e.target.tagName]),true)}""")
 client=p.context.new_cdp_session(p)
 def touch(k,*pts):
  client.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=[dict(x=a,y=b,id=i) for i,a,b in pts]))
 a=r['start']=coordinates(p)
 touch('Start',(1,x,y))
 for i in range(1,7):touch('Move',(1,x+i*7,y+i*3))
 b=r['first']=coordinates(p)
 one=(1,x+42,y+18)
 touch('Start',one,(2,u,v))
 for i in range(1,7):touch('Move',one,(2,u+i*8,v+i*3))
 two=(2,u+48,v+18)
 c=r['second']=coordinates(p)
 touch('End',one if ownerFirst else two)
 d=r['partial']=coordinates(p)
 survivor=two if ownerFirst else one
 for i in range(1,7):
  end=(survivor[0],survivor[1]+6*i,survivor[2])
  touch('Move',end)
 e=r['continued']=coordinates(p)
 touch('End',end)
 z=r['final']=coordinates(p)
 tr=r['trace']=p.evaluate('window.__ux114Touch')
 downs=[t[1] for t in tr if t[0]=='pointerdown' and t[4]=='CANVAS']
 ups=[t[1] for t in tr if t[0]=='pointerup']
 r['valid']=len(downs)==2 and ups==(downs if ownerFirst else downs[::-1]) and isolated(a,b) and not any(t[0]=='pointercancel' for t in tr) and any(t[0]=='pointermove' and t[1]==ups[1] for t in tr[next(i for i,q in enumerate(tr) if q[0]=='pointerup')+1:])
 r['stable']=b==c==d
 r['correct']=r['stable'] and (e==b if ownerFirst else isolated(b,e) and isolated(a,e)) and z==e
 r['history']=key(p,'Control+z')==a and a!=z and key(p,'Control+Shift+z')==z
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for f in out.glob('stage*-'+sys.argv[1]+'.html'):
  matches(f)
  for mode in ['other','owner']:
   dest=Path('outputs',f.stem+'.'+mode)
   if dest.exists() or not f.with_suffix('.1280').exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:run_trial(tab,f,r,mode=='owner')
    except Exception as exc:r['issue']=repr(exc)[:180]
    print(dest.name,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
    dest.write_text(json.dumps(r))
 browser.close()

