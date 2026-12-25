import json,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
data=json.load(open('syntax.json'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page()
 c=p.context.new_cdp_session(p)
 c.send('Runtime.enable')
 for r in data:
  f=Path('..')/r['study']/'outputs'/r['app']
  assert hashlib.sha256(f.read_bytes()).hexdigest()==r['id']
  scripts=p.evaluate("""s=>{let t=document.createElement('template');t.innerHTML=s;return Array.from(t.content.querySelectorAll('script:not([src])')).filter(t=>!t.type||['text/javascript','application/javascript'].includes(t.type.toLowerCase())).map(t=>t.textContent)}""",f.read_text(encoding='utf8'))
  r['classic']=len(scripts)
  r['browser']=[]
  for i,s in enumerate(scripts):
   v=c.send('Runtime.compileScript',{'expression':s,'sourceURL':'about:blank','persistScript':False})
   if 'exceptionDetails' in v:
    err=v['exceptionDetails']
    r['browser'].append([i,err['lineNumber']+1,err.get('exception',{}).get('description','Syntax error').splitlines()[0][:115]])
  if r['browser'] or r['errors']:print(r['study'],r['app'],r['browser'],flush=True)
 b.close()
Path('verified.json').write_text(json.dumps(data,indent=2))
print(len(data),sum(bool(r['classic']) for r in data),sum(bool(r['browser']) for r in data))
