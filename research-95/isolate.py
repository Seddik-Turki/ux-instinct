from commands import issue,sync_playwright,json
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results=[]
 for kind in ['shared','single-frame','two-frames']:
  for mode in ['command','shortcut']:
   p=b.new_page(offline=True)
   element='<textarea aria-label="Notes">Original</textarea>'
   frame='<iframe title="Chat" srcdoc="<textarea aria-label=Chat></textarea>"></iframe>'
   if kind=='two-frames':element='<iframe title="Notes" srcdoc="<textarea aria-label=Notes>Original</textarea>"></iframe>'
   if kind=='shared':frame='<textarea aria-label="Chat"></textarea>'
   p.set_content(element+frame)
   n=p.frame_locator('[title=Notes]').locator('textarea') if kind=='two-frames' else p.locator('textarea').first
   m=p.frame_locator('[title=Chat]').locator('textarea') if kind!='shared' else p.locator('textarea').last
   def act(x,redo=False):
    x.focus()
    if mode=='command':issue(p,'Redo' if redo else 'Undo')
    else:p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
    return [n.input_value(),m.input_value(),x.evaluate("e=>e.ownerDocument.activeElement===e&&e.ownerDocument.hasFocus()")]
   n.focus()
   n.press('Control+Home')
   p.keyboard.insert_text('New ')
   m.focus()
   p.keyboard.insert_text('Other')
   history=[act(n),act(m),act(n,True),act(m,True)]
   ok=history==[['Original','Other',True],['Original','',True],['New Original','',True],['New Original','Other',True]]
   print(kind,mode,ok,history[0])
   results.append(dict(kind=kind,mode=mode,history=history,ok=ok))
   p.close()
 b.close()
Path('isolate.json').write_text(json.dumps(results,indent=2))

