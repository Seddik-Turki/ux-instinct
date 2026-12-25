from playwright.sync_api import sync_playwright
import json,html
from pathlib import Path
def page_markup(layout,reset):
 def field(k):
  chat=k=='chat'
  source='<textarea aria-label="'+k+'"></textarea>'
  if chat:
   action="t.value=''" if reset=='clear' else "let n=t.cloneNode(false); n.value=''; t.replaceWith(n); t=n"
   source+="""<button>Send</button><output></output><script>
    let t=document.querySelector('textarea[aria-label=chat]');
    document.querySelector('button').onclick=()=>{
      document.querySelector('output').textContent=t.value;
      ACTION;
      t.focus();
    };
   </script>""".replace('ACTION',action)
  framed=layout=='both' or (chat and layout=='chat')
  return '<iframe title="'+k+'" srcdoc="'+html.escape(source,quote=True)+'"></iframe>' if framed else source
 return '<!doctype html><meta charset="utf-8">'+field('label')+field('chat')
def trial(b,layout,reset,kind,history):
 p=b.new_page()
 p.set_default_timeout(3000)
 p.set_content(page_markup(layout,reset))
 def area(k):
  sel='iframe[title='+k+']'
  return p.frame_locator(sel) if p.locator(sel).count() else p
 n=area('label').locator('textarea[aria-label=label]')
 m=area('chat').locator('textarea[aria-label=chat]')
 c=p.context.new_cdp_session(p)
 def edit(redo=False):
  if history=='keys':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(65)
 def enter(x,v):
  x.click()
  if kind=='typed':p.keyboard.type(v,delay=24)
  else:p.keyboard.insert_text(v)
  assert x.input_value()==v
 def values():return [n.input_value(),m.input_value()]
 enter(n,'Label')
 enter(m,'Violet')
 area('chat').locator('button').click()
 p.wait_for_timeout(150)
 assert area('chat').locator('output').inner_text()=='Violet'
 assert values()==['Label','']
 enter(m,'Ochre')
 states=[values()]
 for i in [0,1]:
  edit()
  states.append(values())
 edit(True)
 states.append(values())
 n.click()
 edit()
 states.append(values())
 edit(True)
 states.append(values())
 expected=[['Label','Ochre'],['Label',''],['Label',''],['Label','Ochre'],['','Ochre'],['Label','Ochre']]
 p.close()
 return dict(layout=layout,reset=reset,input=kind,history=history,states=states,chat=states[:4]==expected[:4],label=states[4:]==expected[4:],passed=states==expected)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for layout in ['none','chat','both']:
  for reset in ['clear','replace']:
   for kind in ['typed','insert']:
    for history in ['keys','native']:
     r=trial(b,layout,reset,kind,history)
     rows.append(r)
     Path('results.json').write_text(json.dumps(rows,indent=2))
   print(layout,reset,sum(x['passed'] for x in rows[-4:]),rows[-1]['states'],flush=True)
 b.close()

