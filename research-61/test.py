from pathlib import Path
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-58'))
from extra import application,sync_playwright
def read(f):return json.loads(f.read_text(encoding='utf8'))
def text(p):return p.locator('textarea').evaluate_all('xs=>xs.map(e=>e.value)')
def trial(tab,r):
 p=tab()
 fields=p.locator('textarea')
 assert fields.count()==2
 fields.first.fill('Seven ink stones')
 fields.first.press('Control+Home')
 fields.first.press('ArrowRight')
 fields.first.press('ArrowRight')
 p.wait_for_timeout(980)
 p.close()
 q=tab()
 q.wait_for_timeout(300)
 r['partial']=text(q)==['Seven ink stones','']
 r['resumeUI']=q.locator('button:visible').all_inner_texts()
 r['focus']=q.evaluate('document.activeElement.id')
 r['caret']=q.locator('textarea').first.evaluate('e=>e.selectionStart')
 q.locator('textarea').first.fill('Folded card')
 q.locator('textarea').last.fill('Copper plate')
 q.wait_for_timeout(650)
 q.close()
 a=tab()
 r['both']=text(a)==['Folded card','Copper plate']
 a.locator('textarea').first.fill('Folded card')
 a.locator('textarea').last.fill('Copper plate')
 a.locator('form button').last.click()
 a.wait_for_timeout(580)
 r['submitted']=text(a)==['',''] and 'registered' in a.locator('body').inner_text().lower()
 a.close()
 b=tab()
 r['cleared']=text(b)==['','']
 r['overflow']=b.evaluate('document.documentElement.scrollWidth>innerWidth')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted((root/'host').glob('*.html')):
  dest=f.with_suffix('.results')
  if dest.exists():continue
  d={}
  for w in [390,1280]:
   r=d[w]={}
   try:
    with application(b,f,w) as (tab,errs):
     r['errors']=errs
     trial(tab,r)
   except Exception as e:r['needsReview']=str(e)[:120]
  dest.write_text(json.dumps(d,indent=2))
  print(f.stem,d[390],flush=True)
 b.close()
