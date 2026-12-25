from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-303'))
from workflow import *
folder=lab/'cancel'
folder.mkdir(exist_ok=True)
src=get(root/'probe.py')
exec(src[src.index("one='Birch"):src.index('with sync_playwright()')].replace("c.send('Input.insertText',dict(text=one))","c.send('Input.imeSetComposition',dict(text='',selectionStart=0,selectionEnd=0))").replace("if k=='note':save(a,name)","r['preeditLeaked']='かば' in json.dumps(saved(a),ensure_ascii=False)"))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  f=out/(name+'.html')
  for k in ['note','chat']:
   dest=folder/(name+'.'+k+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(name=name,k=k,errors=errors,source=matches(f)['output'])
    try:
     exercise(tab,name,k,r)
     r['ok']=r['setup'] and r['committed']['b'] and not r['preeditLeaked'] and r['final']['b']
    except Exception as e:r['issue']=repr(e)[:250]
    dest.write_text(json.dumps(r))
    print(name,k,r.get('setup'),r.get('committed',{}).get('b'),r.get('final',{}).get('b'),r.get('issue'),flush=True)
 b.close()
