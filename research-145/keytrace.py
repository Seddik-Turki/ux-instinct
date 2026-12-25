from pathlib import Path
s=Path("continuity.py").read_text()
s=s.replace(" getloc(p,'send',name).click()", """ r['events']=[]
 p.on('console',lambda msg:r['events'].append(json.loads(msg.text[8:])) if msg.text.startswith('ux145ev:') else None)
 def attach(frame,label):
  frame.evaluate('''label=>{
   for(const type of ['keydown','click','focusin'])addEventListener(type,e=>console.log('ux145ev:'+JSON.stringify([label,type,e.key,e.target.tagName,e.target.id])),true)
  }''',label)
 for i,frame in enumerate(p.frames):attach(frame,i)
 getloc(p,'send',name).click()""").replace(" p.keyboard.type(nextText,delay=55)",""" r['typing']=[]
 for char in nextText:
  p.keyboard.type(char,delay=55)
  r['typing'].append([char,composer().input_value(),composer().evaluate('e=>document.hasFocus()&&e===document.activeElement')])""").replace("'.continuity'","'.keytrace'")
exec(s)
