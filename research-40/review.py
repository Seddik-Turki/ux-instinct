from gallery import *
import pilot
tasks={
 'beacon':'Type two lines with Enter. Try Ctrl or Cmd plus Enter. Take Beacon offline. Send “Early cue” in Newsroom. Leave an unsent note in Studio. Use Reopen and reconnect. Check each room, including the draft. Start a reply, switch rooms and return.',
 'margin':'Accept the oil change. Undo immediately, then redo. Restart the pair. Add “Olive oil. ” in lowercase before the first method. Wait for autosave, accept the change, wait again and use Reopen. Check all three occurrences and the other suggestion.',
 'prism':'Inspect the assembled projector. Explode it and tap the red holder. Orbit and hide the holder. Resize, then tap the blue lens. Try F twice on the focused viewer and use the fullscreen action.'}
def read(f):return json.loads(f.read_text(encoding='utf8'))
def checkapp(f,app,model,arm,repeat):
 meta=read(f.with_suffix('.json'))
 assert meta['output']==pilot.sha(f.read_bytes())
 assert meta['brief']==pilot.briefs[app] and meta['arm']==arm and meta['model']==model and meta['repeat']==repeat
 prompt=pilot.base+pilot.direction(app)+meta['brief']
 ids=[]
 if arm!='draft':
  d=out/f'{app}-{pilot.draftmodel(app)}-draft.html'
  assert pilot.sha(d.read_bytes())==meta['draft']==read(d.with_suffix('.json'))['output']
  prompt+='\nRevise the draft below to improve its behavior within the existing design. Return the complete file.\n'+d.read_text(encoding='utf8')
  if arm=='skill':
   body=pilot.route.select(meta['brief'])[1]
   if body:
    prompt+='\nInteraction pass\n'+body
    ids=pilot.route.deferred(meta['brief']).split(' checks ')[-1].split(chr(96))[0].split()
 assert meta['topics']==ids and pilot.sha(prompt.encode())==meta['hash']
 code=f.read_text(encoding='utf8')
 assert '</script>' in code.lower()
 return wrap(code).replace("value:{getItem(k){return m.get", "value:new Proxy({getItem(k){return m.get",1).replace("clear(){m.clear()}}});","clear(){m.clear()}},{get:(t,k)=>Reflect.has(t,k)?Reflect.get(t,k):m.get(k),set:(t,k,v)=>{m.set(String(k),String(v));return true},deleteProperty:(t,k)=>{m.delete(k);return true}})});",1).replace('const m=new Map();',"""const m=new Map(__SAVED__),host=window.parent;
 addEventListener('message',e=>{if(e.source===host&&e.data==='read-storage-38')host.postMessage({type:'snapshot-38',pairs:[...m]},'*')});""",1)
def build():
 trials={}
 audit=[]
 for call in read(root/'plan.json'):
  app,model,arm,*rep=call.split()
  repeat=int(rep[0]) if rep else 0
  stem=app+'-'+model.split('-')[-1]+(f'-r{repeat}' if repeat else '')
  f=out/f'{stem}-{arm}.html'
  item=dict(file=f.name,verified=False)
  audit.append(item)
  if not f.with_suffix('.json').exists():continue
  try:content=checkapp(f,app,model,arm,repeat)
  except Exception as e:
   item['reason']=type(e).__name__
   continue
  item['verified']=True
  if repeat:
   if stem not in trials:
    idx=1+sum(k.startswith(app+'-') for k in trials)
    trials[stem]=dict(id=stem,model=model,task=tasks[app],label=app.title()+' · '+str(idx),apps=[None,None])
   trials[stem]['apps'][int(arm=='skill')]=content
 (root/'audit.json').write_text(json.dumps(audit,indent=2))
 records=[v for v in trials.values() if all(v['apps'])]
 if records:
  tmp=root/'Review.tmp'
  tmp.write_text((root/'review.template.html').read_text(encoding='utf8').replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
  tmp.replace(root/'Review.html')
 print('Verified outputs',sum(r['verified'] for r in audit),'pairs',len(records),'excluded',[r['file'] for r in audit if 'reason' in r])
if __name__=='__main__':build()
