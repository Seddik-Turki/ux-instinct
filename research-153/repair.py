from pathlib import Path
import sys
base=Path('../research-150').resolve()
sys.path.insert(0,str(base))
from workflow import *
from queued import queue
for module in ['chat_history','continuity','stale']:
 exec(get(base/(module+'.py')).split('with sync_playwright()')[0])
exec(get(base.parent/'research-151'/'rapid.py').split('def trial(tab,name,r,care):')[1].split('with sync_playwright()')[0].join(['def swift(tab,name,r,care):','']))
name='show1-sol-nudge'
source=out/(name+'.html')
matches(source)
s=get(source)
def patch(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new)
patch('const field = document.querySelector("textarea");','let field = document.querySelector("textarea");')
patch('  field.addEventListener("compositionstart"', '  function bindField(){\n  field.addEventListener("compositionstart"')
patch('  field.addEventListener("blur", () => { commit(); tell("blur"); });','''  field.addEventListener("blur", e => { if(e.target!==field)return; commit(); tell("blur"); });
  }
  bindField();''')
patch('tell("replace", {revision: savedRevision, focused: document.hasFocus()});','''const old=field;
      const focused=document.hasFocus() && document.activeElement===old;
      field=old.cloneNode(false);
      field.value=last="";
      tell("replace",{revision:savedRevision});
      savedRevision="";
      bindField();
      old.replaceWith(field);
      if(focused)field.focus({preventScroll:true});''')
patch('mount("chat", data.focused && document.activeElement === editor.frame);','editor.value="";editor.revision="";')
f=Path('field.html').resolve()
f.write_bytes(s.encode())
f.with_suffix('.json').write_text(json.dumps(dict(source=sha(source.read_bytes()),output=sha(f.read_bytes()),diagnostic=True)))
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['original','online','offline','keys','browser','rapid','care','stale','queue','original2','online2','offline2','rapid2','care2']:
  with application(b,source if mode.startswith('original') else f,1280) as (tab,errors):
   r=rows[mode]=dict(errors=errors)
   def instrumented():
    p=tab()
    p.on('console',lambda m:r.setdefault('blocked',[]).append(m.text[:105]) if 'focus' in m.text.lower() else None)
    return p
   try:
    if mode=='stale':trial(tab,name,r)
    elif mode=='queue':queue(tab,name,r)
    elif mode in ['keys','browser']:check(tab,name,mode,r)
    elif mode.startswith(('rapid','care')):swift(tab,name,r,mode.startswith('care'))
    else:run_case(instrumented,name,r,mode.startswith('offline'))
   except Exception as e:r['issue']=repr(e)[:175]
   Path('results.json').write_text(json.dumps(rows,indent=2))
   print(mode,r.get('pass'),r.get('protected'),r.get('issue'),errors[:1],flush=True)
 b.close()
