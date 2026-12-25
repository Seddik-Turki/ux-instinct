from fulltest import *
import time
revision=root/'revision'
def test_config(tab,r,w):verify(tab(),r)
def held(tab,r,w):
 p=tab()
 fs=lambda:p.evaluate('!!document.fullscreenElement')
 c=canvas(p)
 c.focus()
 p.keyboard.down('f')
 p.wait_for_timeout(410)
 r['entered']=fs()
 p.keyboard.down('f')
 p.wait_for_timeout(420)
 r['stayed']=fs()
 p.keyboard.up('f')
 if fs():p.evaluate('document.exitFullscreen()');p.wait_for_timeout(370)
 r['resetLabel']=button(p,'#full','full').inner_text()
 c.focus()
 c.press('ArrowLeft')
 c.evaluate("""c=>c.dispatchEvent(new KeyboardEvent("keydown",{key:"f",keyCode:229,which:229,code:"KeyF",bubbles:true,cancelable:true}))""")
 p.wait_for_timeout(380)
 r['ime229']=fs()
 if fs():p.evaluate('document.exitFullscreen()');p.wait_for_timeout(320)
 c.focus()
 c.press('ArrowLeft')
 c.evaluate("""c=>{let e=new KeyboardEvent("keydown",{key:"f",code:"KeyF",bubbles:true,cancelable:true});e.preventDefault();c.dispatchEvent(e)}""")
 p.wait_for_timeout(410)
 r['alreadyHandled']=fs()
def build():
 items=[]
 for model in ('sol','astra'):
  name='orbit-'+model+'-guided'
  files=[folder/(name+'.html') for folder in (out,revision)]
  if not all(f.with_suffix('.json').exists() for f in files):continue
  for f in files:matches(f)
  items.append(dict(id=name,model=read(files[0].with_suffix('.json'))['model'],label='Side A · '+str(1+len(items)),apps=[render(get(f)) for f in files],task='Focus the turntable and hold F. Does the viewer stay in fullscreen? Is an exit button accessible without a keyboard? Exit, then spread the parts and try the dial again.'))
 if not items:return
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','64-focus-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 64 · Fullscreen').replace('round58.csv','round64-focus.csv')
 s=s.replace('Skill on ','Revision on ').replace('trial,model,skill,','trial,model,revision,')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'The same starter and user task were used twice. One project guide added advice on shortcut conflicts and keeping an exit button reachable.')
 (root/'Fullscreen.html').write_text(s.replace('__RECORDS__',json.dumps(items).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for folder in (out,revision):
   for model in ['sol','astra']:
    f=folder/f'orbit-{model}-guided.html'
    deadline=time.monotonic()+440
    while not f.with_suffix('.json').exists():
     if time.monotonic()>deadline:raise TimeoutError(f.name)
     time.sleep(4)
    build()
    dest=f.with_suffix('.extended')
    if dest.exists():continue
    tests=[held] if folder==out else [pick,fit,interrupt,full,test_config,held]
    data=suite(b,f,tests)
    dest.write_text(json.dumps(data,indent=2))
  b.close()
