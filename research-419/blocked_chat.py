from pathlib import Path
import json
def fix(file,items):
 p=Path(file+'.py');s=p.read_text(encoding='utf8')
 for old,new in items:
  assert s.count(old)==1,old
  s=s.replace(old,new)
 p.write_text(s,encoding='utf8')
n='show2-astra-control'
p=Path('selectors.json')
c=json.loads(p.read_text(encoding='utf8'));c[n]['noChat']=True
p.write_text(json.dumps(c,indent=2),encoding='utf8')
fix('probe',[(" if k=='send' and", """ if k=='send' and cfg[n].get('noChat'):
  assert not locate(p,n,k).is_visible()
  return
 if k=='send' and"""),(" t=show(p,n,k);t.click();",""" t=show(p,n,k)
 if k=='chat' and cfg[n].get('noChat'):
  assert not t.is_visible() and p.locator('[id=chat]').count()==2
  return
 t.click();""")])
fix('restart',[("   t=show(p,n,'chat');t.click();p.keyboard.type('Reed 36'", """   if cfg[n].get('noChat'):
    r.update(unavailable=True,continued=False)
    for key in stages:
     if key in ('return','final'):p.close();p=tab();p.wait_for_timeout(640)
     if key=='online':p.context.set_offline(False)
     assert not show(p,n,'chat').is_visible()
     snap(key)
    path.write_text(json.dumps(r));print('Verified hidden composer');return
   t=show(p,n,'chat');t.click();p.keyboard.type('Reed 36'""")])
fix('motion',[("   ready(p)","""   if cfg[n].get('noChat'):show(p,n,'label')
   ready(p)""")])
fix('arrows',[("  insert(p,n,'chat','Quiet 72.');ready(p)","""  if cfg[n].get('noChat'):insert(p,n,'label','Quiet 72.')
  else:insert(p,n,'chat','Quiet 72.')
  ready(p)""")])
fix('smoke',[("  snap('typed')","  if cfg[n].get('noChat'):r['sendIssue']='Chat panel hidden'\n  snap('typed')")])
d=Path('calibration/hidden-chat');d.mkdir(parents=True)
for p in Path('checks').glob(n+'.*'):p.rename(d/p.name)

