from playwright.sync_api import sync_playwright
from pathlib import Path
import json
page="""<!doctype html><button id=swap>Switch</button><main></main>
<script>
let i=0,mode,fields=[],dest=document.querySelector('main'),values=['',''];
function mount(){
 let e=fields[i];
 if(mode==='reuse'&&fields[0]){e=fields[0];e.value=values[i]}
 else if(mode==='reuseFrame'&&fields[0]){e=fields[0];e.contentDocument.querySelector('textarea').value=values[i]}
 else if(!e||mode==='newInput'||mode==='newFrame'){
 e=document.createElement(mode.endsWith('Frame')?'iframe':'textarea');
 if(e.tagName==='IFRAME')e.srcdoc='<textarea></textarea>';
 dest.append(e);fields[i]=e;
 }
 e.hidden=false;
}
function begin(method){mode=method;mount()}
document.querySelector('#swap').onclick=()=>{
 let e=dest.querySelector(':not([hidden])');
 values[i]=e.tagName==='IFRAME'?e.contentDocument.querySelector('textarea').value:e.value;
 if(mode.startsWith('new'))e.remove();else e.hidden=true;
 i=1-i;mount()
}
</script>"""
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['reuse','newInput','keepInput','reuseFrame','newFrame','keepFrame']:
  for kind in ['keys','browser']:
   for repeat in range(2):
    p=b.new_page()
    p.set_default_timeout(3500)
    p.set_content(page)
    p.evaluate('begin',mode)
    def field():
     return p.frame_locator('iframe:visible').locator('textarea') if mode.endswith('Frame') else p.locator('textarea:visible')
    field().click()
    p.keyboard.insert_text('Amber 715')
    p.click('#swap')
    field().click()
    p.keyboard.insert_text('Violet 826')
    c=p.context.new_cdp_session(p)
    obs=[]
    for redo in [False,False,True,True]:
     if kind=='keys':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
     else:
      c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
      c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
     p.wait_for_timeout(100)
     obs.append(field().input_value())
    rows.append(dict(mode=mode,kind=kind,repeat=repeat,observed=obs,correct=obs==['','','Violet 826','Violet 826']))
    Path('matrix.json').write_text(json.dumps(rows,indent=2))
    print(mode,kind,obs,flush=True)
    p.close()
 b.close()
