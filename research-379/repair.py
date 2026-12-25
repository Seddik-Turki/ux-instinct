from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-376').resolve()))
from rotate import *
n='show1-sol-nudge'
src=out/(n+'.html')
md=matches(src)
target=Path('draft.html').resolve()
old=b'  const found = new Map();\r\n  for (const draft of records(editor.prefix).sort'
new=b'''  const found = new Map();
  const saved = records(editor.prefix);
  const older = new Set(editor.kind === "chat" ? saved.flatMap(item => item.lineage || []) : []);
  for (const draft of saved.sort'''
def fix():
 raw=src.read_bytes()
 assert raw.count(old)==1
 return raw.replace(old,new).replace(b'!draft.text.trim() || isSent(draft.id)', b'!draft.text.trim() || older.has(draft.id) || isSent(draft.id)')
if __name__=='__main__':
 target.write_bytes(fix())
 target.with_suffix('.json').write_text(json.dumps(dict(source=md['output'],output=sha(target.read_bytes()))))
 results=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in [src,target]:
   for mode in ['send','enter','edited']:
    with application(b,f,1280) as (tab,errors):
     p=tab();p.wait_for_timeout(700)
     t=field(p,n,'chat');t.fill('Birch 722')
     p.wait_for_timeout(650);p.reload();p.wait_for_timeout(800)
     t=field(p,n,'chat');assert value(t)=='Birch 722'
     t.click();p.keyboard.press('End')
     msg='Birch 722'
     if mode=='edited':
      p.keyboard.insert_text(' oak');msg+=' oak';p.wait_for_timeout(390)
     if mode=='enter':p.keyboard.press('Enter')
     else:act(p,n,'send')
     p.wait_for_timeout(520)
     def sent():return not value(field(p,n,'chat')) and loc(p,n,'log').inner_text().count(msg)==1
     ok=sent()
     p.screenshot(path=f.stem+'-'+mode+'.jpg')
     if mode=='edited':Path(f.stem+'.store').write_text(json.dumps(saved(p)))
     p.reload();p.wait_for_timeout(800)
     p.screenshot(path=f.stem+'-reopen-'+mode+'.jpg')
     after=sent()
     results.append([f.stem,mode,ok,after,errors])
     print(results[-1],flush=True)
     assert not errors and ok and after==(f==target or mode!='edited')
  b.close()
 Path('observations.json').write_text(json.dumps(results))
