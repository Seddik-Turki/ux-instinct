from test import *
def test_focus(tab,f,r,mode):
 p=tab()
 p.set_default_timeout(5200)
 p.wait_for_timeout(820)
 name=f.stem
 a=r['start']=coords(p,name)
 pick(p,name,'capsule')
 c=p.locator('canvas:visible').first
 if mode=='canvas':
  c.focus()
  if not focus(c):r['unsupported']=True
 if mode=='click':
  point=settings(name).get('point') or locate(p)
  if not point:raise ValueError('missing point')
  r['point']=point
  p.mouse.click(*point[:2])
 r['owner']=p.evaluate('()=>[document.activeElement.tagName,document.activeElement.className]')
 v=r['selected']=coords(p,name)
 h=r['right']=press(p,name,'ArrowRight')
 e=r['left']=press(p,name,'ArrowLeft')
 r['selectedStable']=a==v
 r['moved']=change(v,h,1)
 r['pass']=a==v and r['moved'] and e==v
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  for mode in ['list','canvas','click']:
   dst=f.with_suffix('.scope'+mode)
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:test_focus(tab,f,r,mode)
    except Exception as e:r['issue']=repr(e)[:150]
    dst.write_text(json.dumps(r))
    print(f.stem,mode,r.get('owner'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
