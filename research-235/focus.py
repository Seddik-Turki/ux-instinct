import sys,json
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from test import *
blue='vase' if n==227 else 'capsule'
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def trial(p,f,r,mode):
 name=f.stem
 p.set_default_timeout(6200)
 p.wait_for_timeout(740)
 p.evaluate("""()=>{window.owned=[];for(const k of ['keydown','keyup'])addEventListener(k,e=>{if(e.key==='ArrowRight')owned.push([k,e.repeat,e.isTrusted,e.target.tagName])},true)}""")
 pick(p,name,blue)
 t=p.locator('input:not([type]):visible,input[type=text]:visible,textarea:visible,[contenteditable=true]:visible').first
 def title():
  if not t.count():control(p,name,'edit|rename|title').click()
  t.click()
  r['type']=t.evaluate('e=>e.tagName')
  assert focus(t)
 def value():return t.evaluate('e=>e.value??e.innerText')
 def snap(k):r[k]=coords(p,name);return r[k]
 def presskey(key,k):p.keyboard.press(key);return snap(k)
 a=snap('start')
 if mode=='text':
  h=presskey('ArrowRight','held')
  title()
  t.press('Control+End')
  old=value()
  p.keyboard.insert_text(' Mint')
  changed=value()
  first=presskey('Control+z','textUndo')
  one=value()
  empty=presskey('Control+z','emptyUndo')
  two=value()
  re=presskey('Control+Shift+z','textRedo')
  three=value()
  r['suffix']=changed==old+' Mint'
  r['textHistory']=r['suffix'] and one==two==old and three==changed
  r['isolated']=h==first==empty==re
  pick(p,name,blue)
  u=presskey('Control+z','undo')
  d=presskey('Control+Shift+z','redo')
  title()
  r['preserved']=value()==changed
  r['events']=p.evaluate('owned')
  r['moved']=change(a,h,1)
  r['scene']=r['moved'] and u==a and d==h
  r['pass']=all(r[k] for k in ['isolated','textHistory','scene','preserved'])
  return
 if mode=='cross':
  p.keyboard.down('ArrowRight')
  h=snap('held')
 else:h=snap('held')
 title()
 p.keyboard.press('Home')
 old=value()
 def caret():return t.evaluate('e=>e.selectionStart??getSelection().focusOffset')
 before=caret()
 p.keyboard.down('ArrowRight')
 v=snap('inTitle')
 r['selection']=[before,caret()]
 r['native']=before==0 and r['selection'][1]==1 and v==h and value()==old
 pick(p,name,blue)
 r['target']=p.evaluate('document.activeElement.tagName')
 back=snap('back')
 p.keyboard.down('ArrowRight')
 e=snap('repeat')
 p.keyboard.up('ArrowRight')
 released=snap('released')
 fresh=presskey('ArrowRight','fresh')
 r['events']=p.evaluate('owned')
 assert all(e[2] for e in r['events'])
 assert [(k,b) for k,b,*_ in r['events']]==[('keydown',False)]+[('keydown',True)]*(2 if mode=='cross' else 1)+[('keyup',False),('keydown',False),('keyup',False)],r['events']
 r['moved']=change(h,fresh,1) and (mode!='cross' or change(a,h,1))
 r['quiet']=v==back==h==e==released
 r['transfer']=r['quiet'] and r['moved'] and r['native']
 u=presskey('Control+z','undo')
 if mode=='cross':
  u2=presskey('Control+z','undo2')
  d1=presskey('Control+Shift+z','redo1')
 else:u2,d1=a,h
 d=presskey('Control+Shift+z','redo')
 r['history']=r['transfer'] and u==h and u2==a and d1==h and d==fresh
 p.wait_for_timeout(440)
 p.reload(timeout=16000)
 p.wait_for_timeout(900)
 r['saved']=snap('reopened')==fresh
 r['pass']=r['history'] and r['saved']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if len(sys.argv)>2 and sys.argv[2] not in f.stem:continue
  for mode in ('cross','fromTitle','text'):
   dest=folder/(f.stem+'.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:trial(tab(),f,r,mode)
    except Exception as e:r['issue']=repr(e)[:175]
    dest.write_text(json.dumps(r))
    print(n,f.stem,mode,r.get('native'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
