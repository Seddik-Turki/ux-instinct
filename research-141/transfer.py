import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-117').resolve()))
from navigation import *
def trial(tab,r,mode):
 p=setup(tab)
 p.set_default_timeout(3500)
 name_button(p).click()
 a=r['start']=coordinates(p)
 p.evaluate("""()=>{window.log=[];for(const type of ['keydown','keyup'])addEventListener(type,e=>{if(e.key==='ArrowRight')log.push([e.type,e.repeat,e.isTrusted])},true)}""")
 for _ in range(3):p.keyboard.down('ArrowRight')
 c=r['held']=coordinates(p)
 if mode=='release':p.keyboard.up('ArrowRight')
 buttons=p.locator('button:visible,[role=button]:visible').filter(has_text=re.compile('workbench',re.I))
 if buttons.count():buttons.first.click()
 else:p.get_by_text(re.compile('^workbench$',re.I)).first.click()
 r['selected']=coordinates(p)
 if mode=='hold':
  for _ in range(2):p.keyboard.down('ArrowRight')
  p.keyboard.up('ArrowRight')
 d=r['released']=coordinates(p)
 e=r['fresh']=key(p,'ArrowRight')
 r['events']=p.evaluate('window.log')
 u=r['undo']=key(p,'Control+z')
 v=r['undo2']=key(p,'Control+z')
 w=r['redo']=key(p,'Control+Shift+z')
 z=r['redo2']=key(p,'Control+Shift+z')
 r['valid']=isolated(a,c) and c[1][0]>a[1][0] and r['events']==[['keydown',False,True]]+[['keydown',True,True]]*(4 if mode=='hold' else 2)+[['keyup',False,True],['keydown',False,True],['keyup',False,True]]
 r['stable']=c==r['selected']==d
 r['freshOnly']=d[0][0]<e[0][0] and d[1:]==e[1:]
 r['grouped']=r['stable'] and r['freshOnly'] and u==c and v==a and w==c and z==e
 p.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if 'prior' in f.stem:continue
  matches(f)
  for mode in ['release','hold']:
   dest=Path(f.stem+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(sha=sha(f.read_bytes()),errors=errors)
    try:trial(tab,r,mode)
    except Exception as ex:r['issue']=repr(ex)[:165]
    dest.write_text(json.dumps(r))
    print(dest.name,r.get('valid'),r.get('stable'),r.get('freshOnly'),r.get('grouped'),r.get('issue'),flush=True)
 b.close()
