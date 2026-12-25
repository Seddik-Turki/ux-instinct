import base64
from pathlib import Path
import sys
lab=Path.cwd()


from common import *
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
def build(rows,page='Review'):
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','435-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 435 · Writing history').replace('round58.csv','round435.csv')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Link tab shares practice storage with one side. New tab is independent. Full screen keeps your edits. ↗ opens a fresh copy in a separate tab. Restarting or changing pairs closes linked previews. Replay shows the same gestures in both versions.</small>',s)
 s=s.replace('Skill on ','Local Undo on ').replace('trial,model,skill,','trial,model,local_undo,').replace('<details><summary>Show task after voting on design</summary>','<details open><summary>Try the same paragraph</summary>').replace('document.querySelector("details").open=false;', 'document.querySelector("details").open=true;')
 s=responsive(s).replace('</style>', '''#panels .screenActions button:last-child::after{content:"New tab"}@media(max-width:404px){#panels .screenActions button:last-child::after{content:none}}</style>''',1)
 s=s.replace('<button id="both">','<button id="compareSize">Replay tests</button><button id="both">',1).replace('<div id="panels">',get(lab/'visual.html')+'<div id="panels">',1)
 s=s.replace('function load(){',get(lab/'visual.js')+chr(10)+'function load(){',1)
 s=s.replace('function load(){',get(root/'toolbar.js')+'\n'+get(root/'peer.js')+'\nfunction load(){releaseLinks();',1)
 s=s.replace("s.querySelector('.row').append(button);","s.querySelector('.row').append(button);registerPeer(f,src,labels[i],s.querySelector('.row'));",1)
 s=s.replace('435-Review-v1','435-'+page+'-v1').replace('round435.csv','round435-'+page+'.csv')
 if page=='Revision':s=s.replace('Round 435 · Writing history','Round 435 · Writing history revisions')
 (lab/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':build()








