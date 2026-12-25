"""Controlled delay in the comparison harness only. Never change model output."""
from gallery import *
hook="""
let waiting=false,release=null;
addEventListener('message',event=>{
 if(event.source!==parent)return;
 if(event.data==='arm'){waiting=true;parent.postMessage('armed','*')}
 if(event.data==='finish'){waiting=false;if(release){release();release=null}parent.postMessage('ready','*')}
});
async function gate(fn,key){
 if(waiting)await new Promise(resolve=>{release=resolve;parent.postMessage('waiting','*')});
 return fn({name:key,mode:'exclusive'})
}
"""
controls="""
 if(index===0){
  const box=document.createElement('div');box.className='row';
  const action=document.createElement('button'),status=document.createElement('small');
  status.setAttribute('role','status');status.textContent='Ready';
  action.textContent='Hold next write';
  action.onclick=()=>f.contentWindow.postMessage(status.textContent==='Ready'?'arm':'finish','*');
  box.append(action,status);s.insertBefore(box,f);
  f.receive=key=>{
   if(!['ready','armed','waiting'].includes(key))return;
   action.textContent=key==='ready'?'Hold next write':'Release';
   status.textContent={ready:'Ready',armed:'Waiting for a write',waiting:'Write on hold'}[key]
  }
 }
"""
records=[]
for stem,title,task in [
 ('dispatch-sol','Cue · delayed send','In Stage type “Lights”, then press Hold next write above the app. Send the message. Once the write is on hold, switch to Sound and type “Ready”. Press Release and revisit Stage. Check both composers and the sent message.'),
 ('museum-astra','Cutaway · selection','Pick the blue vessel in the tree. Rotate the stand, then pick the green peak. Look away from the tree. Which part is selected? Hide it and check again.')]:
 apps=[]
 for path in [root.parent/'labels',root]:
  f=path/'pilot'/(stem+'-skill.html')
  if stem.startswith('museum') and path==root:
   f=path/'pilot'/(stem+'-skill-retry.html')
   checks=json.loads((root/'screen.json').read_text())
   assert len(checks)==4 and all(r['rendered'] for r in checks[2:])
  meta=json.loads(f.with_suffix('.json').read_text())
  assert meta['output']==hashlib.sha256(f.read_bytes()).hexdigest()
  src=wrap(f.read_text(encoding='utf8'))
  if stem.startswith('dispatch'):
   src=src.replace('const q=new Map();',hook+'const q=new Map();').replace("then(()=>fn({name:key,mode:'exclusive'}))","then(()=>gate(fn,key))")
   assert 'then(()=>gate(fn,key))' in src
  apps.append(src)
 assert (root.parent/'labels/pilot'/(stem+'-draft.html')).read_bytes()==(out/(stem+'-draft.html')).read_bytes()
 records.append(dict(id=stem,label=title,model=meta['model'],task=task,apps=apps))
s=(root/'gallery.template.html').read_text(encoding='utf8')
s=s.replace('First impressions','Switch and return').replace('2.10.5 &nbsp;','2.10.5 / 2.10.6 &nbsp;').replace('Skill on ','2.10.6 on ').replace('trial,model,skill,','trial,model,v2106,').replace('ux-instinct-2105-votes','ux-instinct-return')
s=re.sub('Both revisions start.*?Changing trials','Both sides use the skill with the same draft. The viewer includes a retry after an incomplete output. The harness simulates isolated storage and locks. Hold and Release affect the next lock request on that side. Browser dialogs are blocked. Changing trials',s)
s=s.replace("s.append(f);$('panels').append(s)","s.append(f);$('panels').append(s);"+controls).replace("function load(){","""addEventListener('message',e=>{
 for(const f of document.querySelectorAll('iframe'))if(e.source===f.contentWindow&&f.receive)f.receive(e.data)
});
function load(){""")
(root/'Replay.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')

