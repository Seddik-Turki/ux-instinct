from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-257'))
from test import *
name='show1-astra-nudge'
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['canvas','list','tab','title','field']:
  for stem in ['original','adjusted']:
   with application(b,lab/(stem+'.html'),1280) as (tab,errors):
    p=tab()
    p.wait_for_timeout(810)
    p.evaluate("""()=>{window.keyTrace=[];addEventListener('keydown',e=>keyTrace.push([e.key,e.target.tagName,e.target.className,e.isTrusted]),true)}""")
    result=dict(version=stem,mode=mode,errors=errors)
    start=result['start']=coords(p,name)
    rowsel=p.locator('.object-button')
    if mode=='canvas':p.mouse.click(*locate(p)[:2])
    if mode=='list':rowsel.nth(1).click()
    if mode=='tab':
     for _ in range(30):
      p.keyboard.press('Tab')
      if focus(rowsel.nth(1)):break
     assert focus(rowsel.nth(1))
    if mode in ('field','title'):
     field=p.locator('#title' if mode=='title' else 'input[aria-label*="position in metres"]').first
     field.click()
     field.press('Home')
    p.wait_for_timeout(300)
    result['selected']=rowsel.nth(1).get_attribute('aria-pressed')
    result['focus']=p.evaluate('document.activeElement.tagName')
    if mode in ('list','canvas'):assert result['selected']=='true'
    moved=result['moved']=press(p,name,'ArrowRight')
    if mode not in ('field','title'):
     undo=result['undo']=press(p,name,'Control+z')
     redo=result['redo']=press(p,name,'Control+Shift+z')
     result['history']=change(start,moved,1) and start==undo and redo==moved
    else:
     assert moved==start
     result['caret']=field.evaluate('e=>e.selectionStart')
    result['trace']=p.evaluate('keyTrace')
    rows.append(result)
    assert not errors
    print(stem,mode,result['focus'],result.get('history'),result.get('caret'),flush=True)
    Path('keys.json').write_text(json.dumps(rows,indent=2))
 b.close()
