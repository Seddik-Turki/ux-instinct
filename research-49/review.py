from gallery import *
import pilot
tasks={
 'wing':'Compare Enter and modified Enter at different widths. Take Lighting offline and send a cue. Start a note in Sound. Use Reopen, reconnect and check Lighting. Begin a reply in Wardrobe, leave and return.',
 'liner':'Apply the change to the second tape hiss. Undo immediately and redo. Add your own line, allow it to save and use Reopen. Verify the other proposal. The two-tab check runs separately.',
 'kinetic':'Select the red snare in the scene, orbit and fit. Change the width and select the blue tom. Try F twice while focused on the kit. Try another orbit after interrupting a drag.'}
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
 return wrap(code).replace("value:{getItem(k){return m.get", "value:new Proxy({getItem(k){return m.get",1).replace("clear(){m.clear()}}});","clear(){m.clear()}},{get:(t,k)=>Reflect.has(t,k)?Reflect.get(t,k):m.get(k),set:(t,k,v)=>{m.set(String(k),String(v));return true},ownKeys:()=>Array.from(m.keys()),getOwnPropertyDescriptor:(t,k)=>m.has(k)?{value:m.get(k),writable:true,enumerable:true,configurable:true}:undefined,deleteProperty:(t,k)=>{m.delete(k);return true}})});",1).replace('const m=new Map();',"""const m=new Map(__SAVED__),host=window.parent;
 addEventListener('message',e=>{if(e.source===host&&e.data==='read-storage-49')host.postMessage({type:'snapshot-49',pairs:[...m]},'*')});""",1)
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
