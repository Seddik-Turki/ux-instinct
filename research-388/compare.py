import base64
from pathlib import Path
import sys
lab=Path.cwd()

from check import describe
from workflow import *
from preview import preview
from responsive import responsive
def app(f):
 s=preview(f)
 a="const m=new Map(__SAVED__),host=window.parent;"
 assert s.count(a)==1
 s=s.replace(a,a+"""
 function publish(op,key,value){
  if(op==='set'&&m.get(String(key))===String(value))return;
  if(op==='delete'&&!m.has(String(key)))return;
  host.postMessage({type:'pair-delta',op,key:String(key),value:String(value)},'*')
 }
 function fromPeer(e){
  if(e.source!==host||e.data?.type!=='pair-delta')return;
  const {op,key,value}=e.data,oldValue=m.get(key)??null;
  if(op==='set'){if(value===oldValue)return;m.set(key,value)}
  else if(op==='delete'){if(!m.has(key))return;m.delete(key)}
  else if(op==='clear')m.clear();else return;
  dispatchEvent(new CustomEvent('external-store',{detail:{op,key,value}}));
  const signal=new StorageEvent('storage',{key:op==='clear'?null:key,oldValue,newValue:op==='set'?value:null,url:location.href});
  Object.defineProperty(signal,'storageArea',{value:localStorage});
  dispatchEvent(signal)
 }
 addEventListener('message',fromPeer);
 """)
 for a,b in [('m.set(String(k),String(v))',"publish('set',k,v);m.set(String(k),String(v))"),('m.delete(String(k))',"publish('delete',k);m.delete(String(k))"),('clear(){m.clear()}',"clear(){publish('clear');m.clear()}"),('deleteProperty:(t,k)=>{m.delete(k);',"deleteProperty:(t,k)=>{publish('delete',k);m.delete(k);")]:
  s=s.replace(a,b,2 if a.startswith('m.set') else 1)
 if 'const peers=new Map(),storage=' in s:
  s=s.replace('let childWrite=false;',"""addEventListener('external-store',e=>{for(const [f,channel] of peers)if(f.isConnected)f.contentWindow?.postMessage({channel,...e.detail},'*')});
 let childWrite=false;""",1)
  old="if(e.source===parent&&e.data?.channel===channel)update(e.data.op,e.data.key,e.data.value)"
  new="""if(e.source===parent&&e.data?.channel===channel){
   const {op,key,value}=e.data,oldValue=map.get(key)??null;
   update(op,key,value);
   if((op==='set'&&oldValue===value)||(op==='delete'&&oldValue===null))return;
   const signal=new StorageEvent('storage',{key:op==='clear'?null:key,oldValue,newValue:op==='set'?value:null,url:location.href});
   Object.defineProperty(signal,'storageArea',{value:localStorage});dispatchEvent(signal)
  }"""
  assert s.count(old)==1
  s=s.replace(old,new)
 return s
def build():
 assert read(root/"freeze.json")==json.loads(json.dumps(sign()))
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   apps=[];tests=[];samples=[]
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['model']==model
    assert matches(f)['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
    tests.append(describe(f))
    extra={}
    for step in ['turn.top', 'turn.grab', 'turn.turn', 'turn.drop', 'turn.undo', 'turn.redo', 'cancel.escape', 'cancel.drop', 'resize.turn', 'resize.resize', 'resize.tiny', 'resize.drop', 'arrow.picked', 'arrow.once', 'arrow.held', 'arrow.undo', 'arrow.redo', 'oblique.orbit', 'oblique.away', 'oblique.back', 'oblique.drop', 'written', 'back', 'forward', 'sent', 'close-note', 'close-chat']:
     image=out/(f.stem+'.'+step+'.jpg')
     if cfg[f.stem].get('fatal') or cfg[f.stem].get('broken') and '.' in step:image=f.with_suffix('.1280.jpg')
     assert image.exists()
     if image.exists():extra[step]=base64.b64encode(image.read_bytes()).decode()
    samples.append({str(w):base64.b64encode(f.with_suffix('.'+str(w)+'.jpg').read_bytes()).decode() for w in [320,390,600,768,1280]} | extra)
    import limits_report
    for keyname,(image,reading) in limits_report.samples(f).items():
     tests[-1]['limit.'+keyname]=reading
     samples[-1]['limit.'+keyname]=base64.b64encode(image.read_bytes()).decode()
    import linked
    for keyname,(image,reading) in linked.samples(f).items():
     tests[-1][keyname]=reading
     samples[-1][keyname]=base64.b64encode(image.read_bytes()).decode()
    import replay
    for keyname,(image,reading) in replay.views(f).items():
     tests[-1]['restore.'+keyname]=reading
     samples[-1]['restore.'+keyname]=base64.b64encode(image.read_bytes()).decode()
    import tip_report
    for keyname,image,reading in tip_report.summaries(f):
     tests[-1][keyname]=reading
     samples[-1][keyname]=base64.b64encode(image.read_bytes()).decode()
    import siblings_view
    for keyname,image,reading in siblings_view.snapshots(f):
     tests[-1][keyname]=reading
     samples[-1][keyname]=base64.b64encode(image.read_bytes()).decode()
    apps.append(app(f))
   rows.append(dict(id='peer382-'+key,label='Pendular · Pair '+str(len(rows)+1),model=model,apps=apps,tests=tests,samples=samples,task='In front view, drag a weight past a stop and back. Edit the label and start a chat draft. Try Undo in the label. Open Link tab to send the draft from a second tab.'))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','382-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 382 · Pendular').replace('round58.csv','round382.csv')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Link tab shares practice data with one side. Full screen keeps your edits. ↗ opens a fresh copy in a separate tab. Restarting or changing pairs closes linked previews. Replay shows native browser captures.</small>',s)
 s=responsive(s).replace('</style>', '''#panels .screenActions button:last-child::after{content:"New tab"}@media(max-width:382px){#panels .screenActions button:last-child::after{content:none}}</style>''',1)
 s=s.replace('<button id="both">','<button id="compareSize">Replay tests</button><button id="both">',1).replace('<div id="panels">',get(lab/'visual.html')+'<div id="panels">',1)
 s=s.replace('function load(){',get(lab/'visual.js')+chr(10)+'function load(){',1)
 s=s.replace('function load(){',get(root/'toolbar.js')+'\n'+get(root/'peer.js')+'\nfunction load(){releaseLinks();',1)
 s=s.replace("s.querySelector('.row').append(button);","s.querySelector('.row').append(button);registerPeer(f,src,labels[i],s.querySelector('.row'));",1)
 (lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':build()
