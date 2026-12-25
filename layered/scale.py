"""Measure delivery cost, routing behavior and bounded multi-topic retrieval."""
import importlib.util,itertools,time,statistics as stats,tiktoken
from expanded import *
def read(p):return json.loads(p.read_text(encoding='utf8'))
def load(name,path):
 spec=importlib.util.spec_from_file_location(name,path)
 obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
 return obj
released=load('released',root/'release/package/route.py')
def measure_scaling():
 enc=tiktoken.get_encoding('o200k_base')
 size=lambda s:len(enc.encode(s))
 entries=released.library()
 cases=['design a paginated list','edit form','build a video player','implement chat','make a modal','add a tablist','implement autocomplete','file upload','reorder items','build a carousel','date picker','shopping cart','action menu','interactive map','toast','login form']
 unique={}
 for task,a,i,h,m in plan()+jobs():
  msg=request(task,h) if task in samples else t.prompt(task,h)
  assert route.prepare(msg)==released.prepare(msg)
  names,txt=released.select(msg)
  unique[task,h]=dict(task=task,host=h,ids=names,tokens=size(txt),chars=len(txt))
 expected={'viewer':['media'],'editor':['media'],'landing':[],'dashboard':['navigation','edits'],'suggestions':['suggestions'],'chat':['chat','edits'],'tabs':['tabs'],'dialog':['dialog']}
 for u in unique.values():assert set(u['ids'])==set(expected[u['task']]),u
 triples=[]
 for combo in itertools.combinations(range(len(entries)),3):
  ids,body=released.select(' and '.join(cases[i] for i in combo))
  assert set(ids)=={entries[i]['id'] for i in combo},(combo,ids)
  assert len(body)<=released.LIMIT
  triples.append(size(body))
 growth=[]
 requests=['Build a dashboard','Build a media viewer','Create a static page','Build a chat composer in a modal with file upload']
 for n in [16,160,1600]:
  seq=entries+[dict(id='extra'+str(i),pattern='unrelatedtopic'+str(i),text=entries[i%16]['text'],short=entries[i%16]['short']) for i in range(n-16)]
  tokens=[];times=[]
  for msg in requests:
   start=time.perf_counter()
   ids,body=released.select(msg,seq)
   times.append(round((time.perf_counter()-start)*1000,2))
   assert (ids,body)==released.select(msg,entries)
   tokens.append(size(body))
  growth.append(dict(n=n,all=size(route.CORE+'\n'+'\n'.join(e['text'] for e in seq)),selected=tokens,ms=times))
 outcome=dict(prompts=list(unique.values()),triple_count=len(triples),triple_range=[min(triples),max(triples)],growth=growth,base=size(route.CORE),lean=size(Path('compact/lean.md').read_text()),all=size(actual('all','').strip()))
 (root/'scale.json').write_text(json.dumps(outcome,indent=2))
 print(outcome)
if __name__=='__main__':measure_scaling()


