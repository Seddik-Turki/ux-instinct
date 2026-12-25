"""One-token structural repair in a separate directory. No benchmark scores changed."""
from pathlib import Path
import sys,subprocess,json,re,hashlib
base=Path(__file__).resolve().parent
study=base.parent/'research-54'
sys.path.insert(0,str(study))
from folio import immediate,interruption,competing,application,sync_playwright
import dualtab
from review import checkapp
original=study/'pilot/folio-sol-r2-skill.html'
checkapp(original,'folio','gpt-6.1-sol','skill',2)
raw=original.read_bytes()
a=b'hist[i]={past:[],future:[]}});renderEditor(false)'
b=a.replace(b'}});',b'}}});')
assert raw.count(a)==1
fixed=raw.replace(a,b)
def parse(code):
 body=re.findall(rb'<script[^>]*>([\s\S]*?)</script>',code,re.I)
 assert len(body)==1
 return subprocess.run(['node','--check','-'],input=body[0],capture_output=True).returncode
assert parse(raw)!=0 and parse(fixed)==0 and len(fixed)==len(raw)+1
target=base/'diagnostic.html'
target.write_bytes(fixed)
target.with_suffix('.json').write_text(json.dumps(dict(output=hashlib.sha256(fixed).hexdigest(),original=hashlib.sha256(raw).hexdigest())))
def inspect(p):
 p.locator('#copies').click()
 choices=p.locator('dialog[open] #copylist button:visible')
 if not choices.count():return []
 choices.first.click()
 return ['copies','first entry']
dualtab.inspect=inspect
results={}
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  cases=results[w]={}
  for test in [immediate,interruption]+([competing] if w==1280 else []):
   with application(browser,target,w) as (tab,errors):
    r=cases[test.__name__]={'errors':errors}
    try:test(tab,r,w)
    except Exception as e:r['unclear']=str(e)[:145] or type(e).__name__
    print(w,test.__name__,r.get('success'),errors,r.get('unclear'),flush=True)
    (base/'observations.json').write_text(json.dumps(results,indent=2))
 browser.close()
