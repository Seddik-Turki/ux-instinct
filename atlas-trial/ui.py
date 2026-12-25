from trial import *
for f in ['offline.js','serve.py','shell.html']:
 s=read('../instinct2/'+f)
 if f=='serve.py':
  s=s.replace('verify()\n ports','ports').replace('pagecode(uid).replace','pagecode(uid,False).replace').replace("from deck import render,mapping,pagecode,verify","from deck import render,mapping,pagecode")
 if f=='shell.html':
  titles=['Marina dispatch','Team messenger','3D exhibit','Parts store','Guest checkout','Field dashboard','Radio scheduler','Rights catalog','Registration','Subtitle editor','Archive intake','Furniture shop']
  s=re.sub('const apps=.*?;\\n',lambda m:'const apps='+json.dumps({k:[titles[i],k+' · '+titles[i],v.split('\n')[0]] for i,(k,v) in enumerate(cases.items())})+';\n',s)
  s=s.replace("app='desk'","app='Mooring'").replace(' / 24 judged in this mode',' / 72 judged').replace('ux-instinct-v2-votes','ux-instinct-v23-votes')
  s=s.replace('<select id=mode','<select hidden id=mode').replace('<option value=upgrade>Revised vs previous skill</option>','')
  s=s.replace('Revised skill','UX Instinct 2.3').replace('id=delay ','hidden id=delay ').replace('id=fail ','hidden id=fail ')
  s=s.replace("focus-without-user-activation *","fullscreen *; focus-without-user-activation *")
  s=s.replace('390>Phone width','375>Phone width').replace('1152>Desktop','1280>Desktop')
  s=re.sub('<details><summary>How.*?</details>','<details><summary>How this review works</summary><p>Each pair uses one model, the same task and local fixtures. Only one side receives automatic UX guidance. Choose before revealing. Expand a side to test it, then return to compare. The apps implement their own simulations. Use synthetic input. The CSV includes the key, so wait until voting is finished to inspect it.</p></details>',s)
  s=s.replace('Both sides also received identical file format, data API and analytics instructions.','Base request shared by both sides. The automatic guidance stays hidden.').replace('<p id=prompt','<p style="white-space:pre-line" id=prompt')
  s=s.replace("Use local browser mode for history and reload tests.","Use the local server for storage and reload tests.")
  s=s.replace("votes.csv","votes.csv").replace('Votes and notes stay in this tab until you export. Refresh clears them.','Votes and notes are saved locally where supported. Export a CSV for a permanent copy.')
  s=s.replace('const key=()=>',"""const storageKey='ux-atlas-230-blind'
try{let saved=JSON.parse(localStorage.getItem(storageKey)||'{}');choice=saved.choice||{};notes=saved.notes||{}}catch{}
function persist(){try{localStorage.setItem(storageKey,JSON.stringify({choice,notes}))}catch{}}
const key=()=>""").replace('function update(){','function update(){persist();').replace("oninput=()=>notes[key()]=$('reason').value;","oninput=()=>{notes[key()]=$('reason').value;persist()};")
  s=s.replace("all('nav button').forEach","all('nav button').forEach")
  s=s.replace('</style>','dialog{max-width:min(720px,95vw);border:none;border-radius:12px}#prompt{white-space:pre-line}nav{width:100%}#mode[hidden],button[hidden]{display:none}</style>')
 P(f).write_text(s,encoding='utf8')


