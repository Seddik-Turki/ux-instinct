from folio import *
from extra import application
from pathlib import Path
def one(tab,action,mode):
 p=tab()
 doc(p,0)
 def state():
  p.wait_for_timeout(160)
  cards=p.locator('#cards').inner_text().lower()
  return paras(p).all_inner_texts(),'terracotta' in cards,'ochre' in cards
 original=state()
 card=p.locator('#cards .card').filter(has_text=re.compile('terracotta',re.I)).first
 control=card.get_by_role('button',name=re.compile(action,re.I)).first
 if mode=='touch':control.tap()
 else:control.click()
 after=state()
 expected=original[0][:]
 if action=='accept':expected[-1]=re.sub('red clay','terracotta',expected[-1],count=1,flags=re.I)
 r={'decision':after==(expected,False,True),'focus':p.evaluate('document.activeElement.tagName')}
 for name,shortcut,want in [('undo','Control+z',original),('redo','Control+Shift+z',after)]:
  if mode=='touch':
   items=p.get_by_role('button',name=re.compile(r'\b'+name+r'\b',re.I))
   btn=next((b for b in items.all() if b.is_visible() and b.is_enabled()),None)
   if not btn:
    r[name]='no visible button'
    break
   btn.tap()
  else:p.keyboard.press(shortcut)
  r[name]=state()==want
  if not r[name]:break
 p.close()
 return r
if __name__=='__main__':
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for d in (root.parent/'research-31',root):
   f=d/'pilot/folio-sol-skill.html'
   if not f.exists():continue
   results[d.name]={}
   for w in [390,1280]:
    data=results[d.name][w]={}
    for action in ['accept','reject']:
     for mode in ['keyboard','touch']:
      with application(b,f,w) as (tab,errors):
       try:r=one(tab,action,mode)
       except Exception as e:r={'inconclusive':str(e)[:115]}
       r['errors']=errors
       data[action+'-'+mode]=r
    print(d.name,w,data,flush=True)
  b.close()
 (root/'decisions.json').write_text(json.dumps(results,indent=2))
