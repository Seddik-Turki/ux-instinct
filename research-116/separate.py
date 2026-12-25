from pathlib import Path
import sys
base=Path('../research-'+sys.argv[1]).resolve()
sys.path.insert(0,str(base))
from navigation import *
def test(tab,r):
 p=setup(tab)
 name_button(p).click()
 a=r['start']=coordinates(p)
 p.keyboard.down('ArrowRight')
 for _ in range(6):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 c=r['end']=coordinates(p)
 r['held']=isolated(a,c) and c[1][0]>a[1][0]
 d=r['undo']=key(p,'Control+z')
 r['whole']=d==a and r['held']
 r['lastOnly']=isolated(a,d) and d!=c
 r['redo']=d!=c and key(p,'Control+Shift+z')==c
 first=r['first']=key(p,'ArrowLeft')
 second=r['second']=key(p,'ArrowLeft')
 r['taps']=isolated(c,first) and isolated(first,second) and key(p,'Control+z')==first and key(p,'Control+z')==c
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dst=Path(sys.argv[1]+'-'+f.stem+'.check')
  if dst.exists() or not f.with_suffix('.json').exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:test(tab,r)
   except Exception as exc:r['issue']=repr(exc)[:160]
   dst.write_text(json.dumps(r))
   print(dst.name,r.get('whole'),r.get('lastOnly'),r.get('taps'),r.get('issue'),flush=True)
 b.close()
