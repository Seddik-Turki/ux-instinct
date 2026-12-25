import base64
from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-327'))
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
 assert read(lab/"freeze.json")==json.loads(json.dumps(sign()))
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   apps=[];tests=[];samples=[]
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['model']==model
    assert matches(f)['hint']==('' if arm=='control' else get(lab/'revised.txt').strip())
    test={}
    for k in ['note','chat']:
     d=read(lab/'conflicts'/(f.stem+'.'+k+'.json'))
     assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
     test[k]=d['pairs']
    tests.append(test)
    samples.append({str(w):base64.b64encode(f.with_suffix('.'+str(w)+'.jpg').read_bytes()).decode() for w in [320,390,600,768,1280]})
    apps.append(app(f))
   rows.append(dict(id='peer327-'+key,label='Offprint · Pair '+str(len(rows)+1),model=model,apps=apps,tests=tests,samples=samples,task='In Drift, type Lime 618 in chat. Click Link tab for this side. Send the draft there if available. Return to the first tab and undo, then redo in the composer. Does the sent draft return? Try editing the article across tabs too.'))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','327-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 327 · Linked views').replace('round58.csv','round327.csv')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Link tab shares practice data with one side. The ↗ button starts an independent copy. Restarting or changing pairs closes linked previews. Same controls as 325 with four new assisted builds. The recorded tests use separate browser tabs.</small>',s)
 s=responsive(s)
 s=s.replace('<button id="both">','<button id="openLab">Try conflicting drafts</button><button id="compareSize">Compare sizes</button><button id="both">',1).replace('<div id="panels">',get(lab/'lab.html')+get(lab/'visual.html')+'<div id="panels">',1)
 s=s.replace('function load(){',get(lab/'lab.js')+chr(10)+get(lab/'visual.js')+chr(10)+'function load(){',1)
 s=s.replace('function load(){',get(root/'toolbar.js')+'\n'+get(lab/'peer.js')+'\nfunction load(){releaseLinks();',1)
 s=s.replace("s.querySelector('.row').append(button);","s.querySelector('.row').append(button);registerPeer(f,src,labels[i],s.querySelector('.row'));",1)
 (lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':build()
