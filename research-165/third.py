from pathlib import Path
exec(Path('native.py').read_text().split('with sync_playwright()')[0])
def check(b,layout,kind,history):
 p=b.new_page()
 p.set_content('<input aria-label="title">'+page_markup(layout,'replace'))
 n=(p.frame_locator('iframe[title=label]') if layout=='both' else p).locator('textarea[aria-label=label]')
 title=p.locator('input')
 chat=p.frame_locator('iframe[title=chat]').locator('textarea')
 c=p.context.new_cdp_session(p)
 def enter(el,s):
  el.click()
  if kind=='typed':p.keyboard.type(s,delay=26)
  else:p.keyboard.insert_text(s)
 def snap():return [e.input_value() for e in (title,n,chat)]
 enter(title,'Orbit')
 enter(n,'Label')
 enter(chat,'Ochre')
 states=[snap()]
 for el,redo in [(n,False),(n,False),(n,True),(title,False),(title,True)]:
  el.click()
  if history=='keys':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(70)
  states.append(snap())
 expected=[['Orbit','Label','Ochre'],['Orbit','','Ochre'],['Orbit','','Ochre'],['Orbit','Label','Ochre'],['','Label','Ochre'],['Orbit','Label','Ochre']]
 p.close()
 return dict(layout=layout,input=kind,history=history,states=states,passed=states==expected)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for layout in ['chat','both']:
  for kind in ['typed','insert']:
   for history in ['keys','native']:rows.append(check(b,layout,kind,history))
  print(layout,sum(r['passed'] for r in rows[-4:]),rows[-1]['states'],flush=True)
 Path('third.json').write_text(json.dumps(rows,indent=2))
 b.close()
