from pathlib import Path
import sys
base=Path('../research-145').resolve()
sys.path.insert(0,str(base))
from workflow import *
from queued import queue
for module in ['chat_history','continuity','stale']:
 exec(get(base/(module+'.py')).split('with sync_playwright()')[0])
names=['show1-sol-nudge','show2-astra-nudge']
def prepare(name):
 source=out/(name+'.html')
 matches(source)
 s=get(source)
 def replace(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 if 'sol' in name:
  replace('pending = revision;', 'if (document.activeElement === button) editor.focus();\n      pending = revision;')
 else:
  replace("if(m.type==='submit'&&cfg.chat)submit();","if(m.type==='submit'&&cfg.chat){if(document.hasFocus()&&!ime)field.focus();submit()}")
  replace("if(f?.ready)post(f,{type:'submit'});","if(f?.ready){if(document.activeElement===$('#send'))f.el.contentWindow.focus();post(f,{type:'submit'})}")
  replace('if(field)field.replaceWith(next);','if(field){const old=field;field=next;old.replaceWith(next)}')
  replace("if(!ime){commit();applyPending()}","if(next===field&&!ime){commit();applyPending()}")
 f=Path(name+'.html').resolve()
 f.write_bytes(s.encode())
 f.with_suffix('.json').write_text(json.dumps(dict(source=sha(source.read_bytes()),output=sha(f.read_bytes()),diagnostic=True)))
 return source,f
if __name__=='__main__':
 name=names[int(sys.argv[1])]
 source,f=prepare(name)
 rows={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for mode in ['online','offline','stale','keys','browser','queue','online2','offline2','stale2']:
   with application(b,f,1280) as (tab,errors):
    r=rows[mode]=dict(errors=errors)
    try:
     if mode.startswith('stale'):trial(tab,name,r)
     elif mode=='queue':queue(tab,name,r)
     elif mode in ['keys','browser']:check(tab,name,mode,r)
     else:run_case(tab,name,r,mode.startswith('offline'))
    except Exception as e:r['issue']=repr(e)[:180]
    Path(name+'.results').write_text(json.dumps(rows,indent=2))
    print(mode,r.get('pass'),r.get('protected'),r.get('issue'),errors[:1],flush=True)
  b.close()

