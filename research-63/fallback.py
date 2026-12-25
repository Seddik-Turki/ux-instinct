from pathlib import Path
import sys,json,re,hashlib
root=Path(__file__).resolve().parent
source=root.parent/'research-58'
sys.path.insert(0,str(source))
from gallery import wrap
get=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(get(f))
def render(code):
 return wrap(code).replace("value:{getItem(k){return m.get", "value:new Proxy({getItem(k){return m.get",1).replace("clear(){m.clear()}}});","clear(){m.clear()}},{get:(t,k)=>Reflect.has(t,k)?Reflect.get(t,k):m.get(k),set:(t,k,v)=>{m.set(String(k),String(v));return true},ownKeys:()=>Array.from(m.keys()),getOwnPropertyDescriptor:(t,k)=>m.has(k)?{value:m.get(k),writable:true,enumerable:true,configurable:true}:undefined,deleteProperty:(t,k)=>{m.delete(k);return true}})});",1).replace('const m=new Map();',"""const m=new Map(__SAVED__),host=window.parent;
 addEventListener('message',e=>{if(e.source===host&&e.data==='read-storage-63')host.postMessage({type:'snapshot-63',pairs:[...m]},'*')});""",1)
def build(name,display,task):
 records=[]
 for model,side in [('sol','inline'),('astra','inline')]:
  apps=[]
  prompts=set()
  for arm in ['guide',side]:
   f=root/'valid'/f'{name}-{model}-{arm}.html'
   if not f.with_suffix('.json').exists():break
   meta=read(f.with_suffix('.json'))
   if not meta['valid']:break
   assert meta['output']==hashlib.sha256(f.read_bytes()).hexdigest()
   prompts.add(meta['prompt'])
   apps.append(render(get(f)))
  if len(apps)<2:continue
  assert prompts=={read(root/'exclusions.json')['expected']}
  records.append(dict(id=f'{name}-{model}-{side}',label=display+' · '+str(len(records)+1),task=task,model=meta['model']+' · '+side,apps=apps))
 if not records:return
 s=get(source/'review.template.html').replace('58-v1','63-'+name+'-fallback-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 63').replace("round58.csv","round63-"+name+"-fallback.csv")
 s=s.replace('Skill on ','Setup on ').replace('trial,model,skill,','trial,model,setup,')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both sides received the same page and task. The same portable skill was present on both sides. One project included a topic map. The other gave short interaction guidance directly in its project instructions. Setup marks the latter. This follow-up reuses the earlier topic map output.')
 (root/(display+'-fallback.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 print(display,len(records))
if __name__=='__main__':
 build('loom','Loom','Try Enter and Shift+Enter. Type an unsent note in Cutting. Check Fitting, then come back. While offline, send a note in Cutting and start a different draft in Fitting. Use Reopen and reconnect. Which room has each note? Try reconnecting twice.')

