from pathlib import Path
import itertools,json
from playwright.sync_api import sync_playwright
page="""<!doctype html><meta charset="utf-8">
<label>Notes<textarea id="notes"></textarea></label>
<form><label>Draft<textarea id="chat"></textarea></label><button>Send</button></form>
<output></output>
<script>
const form=document.querySelector('form'),transcript=document.querySelector('output')
form.addEventListener('submit',e=>{
 e.preventDefault()
 const field=form.querySelector('textarea')
 transcript.textContent=field.value
 ACTION
 form.querySelector('textarea').focus()
})
</script>"""
options={'clear':"field.value=''","reset":"form.reset()","replace":"const fresh=field.cloneNode(false);fresh.value='';field.replaceWith(fresh)","recreate":"form.querySelector('label').innerHTML='Draft<textarea id=chat></textarea>'"}
def trial(p,method,kind,notes):
 p.set_content(page.replace('ACTION',options[method]))
 n=p.locator('#notes')
 m=p.locator('#chat')
 def edit(t,value):
  t.click()
  p.keyboard.insert_text(value)
 if notes:edit(n,'Care 518')
 edit(m,'Signal 419')
 p.locator('button').click()
 result=dict(sent=m.input_value(),log=p.locator('output').inner_text(),focus=m.evaluate('e=>e===document.activeElement'))
 edit(m,'Iris 174')
 c=p.context.new_cdp_session(p)
 for step in ['undo','again','redo','notes']:
  if step=='notes':
   if not notes:break
   n.click()
  else:m.click()
  if kind=='keys':p.keyboard.press('Control+Shift+z' if step=='redo' else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if step=='redo' else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(70)
  result[step]=[n.input_value(),m.input_value()]
 result['draft']=result['sent']=='' and result['log']=='Signal 419' and result['undo'][1]==result['again'][1]=='' and result['redo'][1]=='Iris 174'
 result['isolated']=result['draft'] and (not notes or (result['again'][0]==result['redo'][0]=='Care 518' and result['notes']==['','Iris 174']))
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for method,kind,notes in itertools.product(options,['keys','browser'],[False,True]):
  p=b.new_page()
  r=trial(p,method,kind,notes)
  rows.append(dict(method=method,kind=kind,notesActive=notes,version=b.version,**r))
  p.close()
  print(method,kind,notes,r['draft'],r['isolated'],r['redo'],flush=True)
 b.close()
 Path('results.json').write_text(json.dumps(rows,indent=2))

