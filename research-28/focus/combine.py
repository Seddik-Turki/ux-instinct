"""Build the blind review desk without modifying any generated app."""
from gallery import *
parent=root.parent
records=[]
prompts={
 'doc':'Add “The late stalls were quiet.” to the beginning of the closing paragraph. Accept the proposal for the later occurrence. Check both phrases, undo the review and redo it. Compare the visible controls and Ctrl/Cmd+Z separately.',
 'resume':'Create a film. Complete step one and save your technical notes on step two. Return through Your entries. Check the step, the field you land on and the notes. For a conflict test open the separate two-tab exercise.',
 'chat':'Queue the same short note twice while offline. Switch rooms and type an unsent draft, then reconnect. Check both copies appear only where intended. Try Shift+Enter and Enter.',
 'parts':'Pick the amber cap in the scene. Frame it and orbit. Select the stem, return to overview and inspect the selection. Expand this side to change the viewport and try picking the cap again.'}
for batch,version in [('revision','2.8.1'),('focus','2.8.2'),('cross','2.8.2')]:
 folder=parent/batch/'pilot'
 for source in sorted(folder.glob('*-skill.html')):
  stem=source.stem.removesuffix('-skill')
  name=stem.split('-')[0]
  if not (folder/(stem+'-control.json')).is_file():continue
  if not source.with_suffix('.json').is_file():continue
  apps=[]
  model=None
  for arm in ['control','skill']:
   f=folder/(stem+'-'+arm+'.html')
   meta=json.loads(f.with_suffix('.json').read_text())
   assert meta['arm']==arm and meta['output']==hashlib.sha256(f.read_bytes()).hexdigest()
   if model:assert model==meta['model']
   model=meta['model']
   apps.append(wrap(f.read_text(encoding='utf8')))
  records.append(dict(id=batch+'-'+stem,label=tasks[name][0],model=model,version=version,task=prompts[name],apps=apps))
for i,r in enumerate(records):r['label']=f"{i+1:02}  {r['label']}"
s=(root/'gallery.template.html').read_text(encoding='utf8')
s=s.replace('UX Instinct 2.8.2','UX Instinct').replace("+' · '+records[index].model", "+' · '+records[index].model+' · v'+records[index].version")
s=s.replace('trial,model,skill','trial,version,model,skill').replace('[r.id,r.model,','[r.id,r.version,r.model,')
s=s.replace('ux-instinct-28-votes','ux-instinct-review-votes')
s=s.replace('id="design"', 'id="design" role="group" aria-label="Visual preference"').replace('id="behavior"', 'id="behavior" role="group" aria-label="Interaction preference"')
s=s.replace('id="result"','id="result" aria-live="polite"')
s=s.replace("s.classList.toggle('active',mode===labels[i])","{s.classList.toggle('active',mode===labels[i]);s.querySelector('button').textContent=mode===labels[i]?'Show both':'Expand '+labels[i]}")
s=s.replace("function load(){","function load(){document.querySelector('details').open=false;")
s=s.replace('<button id="both">','<button id="next">Next pair →</button><button id="both">').replace("$('reset').onclick=load;", """$('reset').onclick=load;
$('next').onclick=()=>{index=(index+1)%records.length;$('trial').value=index;load()};""")
s=s.replace('summary>Try','summary style="cursor:pointer">Try')
s=s.replace("document.createElement('button');b.textContent=x", "document.createElement('button');b.textContent=x")
s=s.replace('One gets general feedback','Each pair is shuffled. One gets general feedback')
s=s.replace("function layout(){","index=Math.max(0,records.findIndex(r=>r.id===location.hash.slice(1)));$('trial').value=index;\nfunction layout(){")
s=s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c'))
(parent/'Review.html').write_text(s,encoding='utf8')
print([r['id'] for r in records])
