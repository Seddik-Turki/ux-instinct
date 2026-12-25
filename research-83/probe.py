from study import *
import time,csv
sys.path.insert(0,str(root.parent/'research-63'))
from buildreview import render
from extra import application,sync_playwright
def matches(f):
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 assert sha(prompt('folio').encode())==meta['prompt']==read(root/'freeze.json')['prompts']['folio']
 return meta
def field(p):return p.locator('textarea:visible').first
def saved(p):return p.evaluate('Object.entries(localStorage)')
def measure(tab,r):
 p=tab()
 x=field(p)
 r['start']=x.input_value()
 assert r['start']
 r['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
 r['buttons']=p.locator('button:visible').all_inner_texts()[:12]
 x.focus()
 x.press('Control+Home')
 p.keyboard.insert_text('Note: ')
 p.wait_for_timeout(1250)
 r['before']=x.input_value()
 assert r['before']=='Note: '+r['start']
 r['base']=saved(p)
 x.evaluate("""e=>{e.setSelectionRange(6,6);window.ev=[];for(const n of ['compositionstart','compositionend','input'])e.addEventListener(n,v=>ev.push([n,v.isTrusted,v.isComposing,e.value.slice(0,14)]))}""")
 session=p.context.new_cdp_session(p)
 for t in ['み','みな','みなと']:
  session.send('Input.imeSetComposition',dict(text=t,selectionStart=len(t),selectionEnd=len(t)))
  p.wait_for_timeout(135)
 p.wait_for_timeout(1200)
 trace=p.evaluate('ev')
 assert sum(e[0]=='input' and e[1] and e[2] for e in trace)>=3 and not any(e[0]=='compositionend' for e in trace)
 r['during']=saved(p)
 assert x.input_value().startswith('Note: みなと')
 session.send('Input.insertText',dict(text='港'))
 p.wait_for_timeout(1200)
 r['confirmed']=x.input_value()
 r['pairs']=saved(p)
 r['correct']=r['confirmed']=='Note: 港'+r['start']
 r['storedPreview']=any('み' in v for k,v in r['during'])
 r['staleHistory']=any('み' in v for k,v in r['pairs'])
 x.press('Control+z')
 p.wait_for_timeout(320)
 r['undo']=x.input_value()
 r['atomic']=r['correct'] and r['undo']==r['before']
 x.press('Control+Shift+z')
 p.wait_for_timeout(1250)
 r['redo']=x.input_value()
 r['redoCorrect']=r['atomic'] and r['redo']==r['confirmed']
 p.reload()
 p.wait_for_timeout(350)
 r['afterReload']=field(p).input_value()
 r['survived']=r['correct'] and r['afterReload']==r['confirmed']
 for k,target in [('base','before'),('during','before'),('pairs','confirmed')]:
  p.evaluate('pairs=>{localStorage.clear();for(const [k,v] of pairs)localStorage.setItem(k,v)}',r[k])
  p.reload()
  p.wait_for_timeout(310)
  r[k+'Text']=field(p).input_value()
  r[k+'Intact']=r[k+'Text']==r[target]
def run(fn,suffix):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,m,a in plan:
   f=out/f'{k}-{m.split("-")[-1]}-{a}.html'
   dest=f.with_suffix(suffix)
   if dest.exists():continue
   deadline=time.monotonic()+400
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   if not f.exists():break
   matches(f)
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:fn(tab,r)
    except Exception as exc:r['review']=str(exc)[:160] or type(exc).__name__
    dest.write_text(json.dumps(r))
    print(f.stem,{k:v for k,v in r.items() if type(v)==bool or k in ['review','errors']},flush=True)
  b.close()
if __name__=='__main__':run(measure,'.ime')
