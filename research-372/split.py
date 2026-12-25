from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-355'))
from workflow import *
stages={'typed':'Edit first story','other':'Edit second story','back':'Return to first','undo':'Undo first manuscript edit','check':'Check second story','redo':'Redo first edit','again':'Recheck second story','fresh':'Reopen the first'}
def run(tab,n,r):
 p=tab();p.wait_for_timeout(850);act(p,n,'home')
 def current():return [value(field(p,n,k)) for k in ['note','chat']]
 def snap(k):
  p.wait_for_timeout(350)
  r[k]=current()
  p.screenshot(path=lab/(n+'.'+k+'.jpg'),quality=78)
 def edit(m,t):
  start=current()
  write(p,field(p,n,'note'),m)
  write(p,field(p,n,'chat'),t)
  return [m+start[0],t+start[1]]
 def history(redo):
  field(p,n,'note').click()
  p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  p.wait_for_timeout(480)
 initial=r['initial']=current()
 a=edit('Flax 680 ','Clove 736')
 snap('typed');act(p,n,'other')
 b=edit('River 210 ','Moss 462')
 snap('other')
 act(p,n,'home');snap('back')
 r['setup']=r['typed']==a==r['back'] and r['other']==b
 assert r['setup'],'setup mismatch'
 history(False);snap('undo')
 act(p,n,'other');snap('check')
 act(p,n,'home');history(True);snap('redo')
 act(p,n,'other');snap('again')
 p.close(run_before_unload=False)
 p=tab();p.wait_for_timeout(970);act(p,n,'home');snap('fresh')
 r['undoNote']=r['undo']==[initial[0],a[1]]
 r['draftSafe']=all(r[k][1]==a[1] for k in ['back','undo','redo','fresh'])
 r['otherSafe']=all(r[k]==b for k in ['check','again'])
 r['redoNote']=r['undoNote'] and r['redo']==a
 r['stored']=r['fresh']==a
 r['ok']=r['redoNote'] and r['draftSafe'] and r['otherSafe'] and r['stored']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   f=out/(n+'.html');dest=lab/(n+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:run(tab,n,r)
    except Exception as e:r['issue']=repr(e)[:170]
    dest.write_text(json.dumps(r))
    print(n,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
  b.close()
