from playwright.sync_api import sync_playwright
import json
cases={
 'reuse':"editor.value=''",
 'replace':"editor.replaceWith(document.createElement('textarea'))",
 'hide':"editor.hidden=true;document.body.append(document.createElement('textarea'))",
 'separate':"editor.remove();document.body.append(document.createElement('textarea'))"
}
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for case,js in cases.items():
  for effect in ['none','autosave']:
   p=b.new_page(offline=True)
   p.set_content("""<textarea id="original"></textarea><script>const editor=document.querySelector('textarea'); window.events=[];document.addEventListener('input',e=>events.push([e.target.id,e.inputType,e.target.value]));</script>""")
   editor=p.locator('textarea:visible')
   editor.focus()
   p.keyboard.insert_text('Rose 235')
   if effect=='autosave':p.evaluate("editor.addEventListener('input',e=>{if(e.inputType=='historyUndo')editor.value=''})")
   p.evaluate(js)
   editor.focus()
   editor.press('Control+z')
   u=editor.input_value()
   editor.press('Control+Shift+z')
   r=editor.input_value()
   rows.append(dict(case=case,effect=effect,undo=u,redo=r,events=p.evaluate('events')))
   print(case,effect,repr(u),repr(r),flush=True)
   p.close()
 b.close()
open('minimal.json','w').write(json.dumps(rows,indent=2))

