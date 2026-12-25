from pathlib import Path
import sys,json,hashlib,csv,re
here=Path(__file__).resolve().parent
base=here.parent/'research-73'
sys.path.insert(0,str(here.parent/'research-63'))
from buildreview import render,get,read
from extra import application,sync_playwright
files={'plain':base/'prior/page-astra-control.html','previous':base/'prior/page-astra-guided.html','guided':base/'outputs/page-astra-guided.html'}
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
for f in files.values():
 meta=read(f.with_suffix('.json'))
 assert meta['output']==sha(f) and meta['prompt']==read(base/'freeze.json')['prompts']['page']
def field(p):return p.locator('textarea:visible').first
def accept(p):return p.get_by_role('button',name=re.compile('Accept',re.I)).first
def state(p):
 a=accept(p)
 return dict(text=field(p).input_value(),pending=a.is_visible() and a.is_enabled())
def saved(p):return p.evaluate('Object.entries(localStorage)')
parts=['み','みな','みなと']
final='港'
def run(tab,r,cancel=False):
 p=tab()
 x=field(p)
 x.focus()
 x.press('Control+Home')
 p.keyboard.insert_text('Note: ')
 p.wait_for_timeout(540)
 r['before']=state(p)
 assert r['before']['pending'] and r['before']['text'].startswith('Note: ')
 if cancel:
  accept(p).click()
  p.wait_for_timeout(250)
  r['accepted']=state(p)
  assert not r['accepted']['pending']
  x.focus()
  x.press('Control+z')
  p.wait_for_timeout(250)
  r['baselineUndo']=state(p)==r['before']
  if not r['baselineUndo']:return
 x.evaluate("""e=>{e.setSelectionRange(6,6);window.ev=[];for(const n of ['compositionstart','compositionend','input'])e.addEventListener(n,v=>ev.push([n,v.isTrusted,v.isComposing,e.value.slice(0,14)]))}""")
 session=p.context.new_cdp_session(p)
 def compose(t):session.send('Input.imeSetComposition',dict(text=t,selectionStart=len(t),selectionEnd=len(t)))
 for t in parts:
  compose(t)
  p.wait_for_timeout(135)
 p.wait_for_timeout(520)
 trace=p.evaluate('ev')
 assert sum(e[0]=='input' and e[1] and e[2] for e in trace)>=3 and not any(e[0]=='compositionend' for e in trace)
 r['during']=saved(p)
 r['preview']=state(p)
 assert r['preview']['text'].startswith('Note: '+parts[-1])
 if cancel:compose('')
 else:session.send('Input.insertText',dict(text=final))
 p.wait_for_timeout(540)
 r['events']=p.evaluate('ev')
 r['after']=state(p)
 r['pairs']=saved(p)
 r['storedPreview']=any('み' in v for k,v in r['during'])
 r['staleHistory']=any('み' in v for k,v in r['pairs'])
 expected=dict(r['before'])
 if not cancel:expected['text']='Note: '+final+expected['text'][6:]
 r['correct']=r['after']==expected
 if not cancel:
  x.press('Control+z')
  p.wait_for_timeout(280)
  r['undo']=state(p)
  r['atomic']=r['undo']==r['before']
 x.press('Control+Shift+z')
 p.wait_for_timeout(280)
 r['redo']=state(p)
 r['redoCorrect']=r['redo']==(r['accepted'] if cancel else expected)
 p.close()
 q=tab()
 q.evaluate('pairs=>{localStorage.clear();for(const [k,v] of pairs)localStorage.setItem(k,v)}',r['during'])
 q.reload()
 q.wait_for_timeout(330)
 r['recovery']=state(q)
 r['safeRecovery']=r['recovery']==r['before']
def test(items):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,f in items.items():
   for cancel in [False,True]:
    label=k+('-cancel' if cancel else '-commit')
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors,sha=sha(f))
     run(tab,r,cancel)
     assert not errors
     (here/(label+'.json')).write_text(json.dumps(r,indent=1))
     print(label,{a:v for a,v in r.items() if type(v)==bool},flush=True)
  b.close()
if __name__=='__main__':test(files)
