from test import *
import sys
def load_trial(key):
 source=get(root.parent/('research-'+{'reopen':'282/recovery','interrupt':'282/interrupt','reload':'277/run','hold':'277/repeat'}[key]+'.py'))
 scope=dict(globals(),folder=out)
 exec(source[source.index('def trial('):source.index('with sync_playwright()')],scope)
 return scope['trial']
def title(p,name,r):
 p.wait_for_timeout(740)
 t=p.locator(settings(name).get('title','input:not([type]):visible,input[type=text]:visible,[contenteditable=true]:visible')).first
 t.click()
 p.keyboard.press('Control+a')
 p.keyboard.insert_text('Blue Hour')
 p.keyboard.press('ArrowLeft')
 p.keyboard.press('Shift+ArrowLeft')
 p.keyboard.insert_text('X')
 text=lambda:t.evaluate('e=>e.value??e.innerText')
 r['selection']=text()=='Blue HoXr'
 p.keyboard.press('Control+z')
 r['undo']=text()=='Blue Hour'
 p.keyboard.press('Control+Shift+z')
 r['redo']=text()=='Blue HoXr'
 r['ok']=all(r[k] for k in ['selection','undo','redo'])
def row(p,name,r):
 p.wait_for_timeout(840)
 r['before']=coords(p,name)
 sel=settings(name).get('row')
 if sel:t=p.locator(sel).first
 else:
  t=p.get_by_text(re.compile(r'\biris\b',re.I)).filter(visible=True).first
 if not t.count():
  r.update(ok=False,missing=True)
  return
 t.click(timeout=3500)
 r['focus']=p.evaluate('document.activeElement.tagName')
 r['picked']=coords(p,name)
 r['after']=press(p,name,'ArrowRight')
 r['moved']=change(r['picked'],r['after'],1)
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['ok']=r['before']==r['picked']==r['undo'] and r['moved'] and r['redo']==r['after']
cases={k:load_trial(k) for k in ['reopen','interrupt','hold','reload']}
cases['title']=title
cases['row']=row
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if not f.with_suffix('.1280').exists() or (len(sys.argv)>1 and sys.argv[1] not in f.stem):continue
  for k,fn in cases.items():
   dest=f.with_suffix('.'+k)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:fn(tab(),f.stem,r)
    except Exception as e:r['issue']=repr(e)[:160]
    dest.write_text(json.dumps(r))
    print(f.stem,k,r.get('setup'),r.get('ok'),r.get('issue'),errors[:1],flush=True)
    if 'issue' in r:break
 b.close()
