import json,re,random,subprocess,shutil,tempfile,sys,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sha=lambda b:hashlib.sha256(b).hexdigest()
for k,h in read(root/'freeze.json').items():assert sha((root/k).read_bytes())==h
def run(name,model):
 data=read(root/'held.json' if name=='held' else root.parent/'research-59/fresh.json')
 indices=list(range(len(data)))
 random.Random('assignment-'+name).shuffle(indices)
 guide=get(root/'map.txt')
 prompt="""Classify each independent user request for an interaction pass. Do not build apps or use tools. Choose up to three topic IDs only from the guide. Use [] when no listed behavior fits. Output JSON only, one object mapping every sequential request number to its array of IDs, no other text.

"""+guide+'\n'+json.dumps({str(i+1):data[j][1] for i,j in enumerate(indices)},ensure_ascii=False)
 dest=root/(name+'-'+model.split('-')[-1]+'.json')
 if not dest.exists():
  import guard
  dest.with_suffix('.attempt').touch(exist_ok=False)
  with tempfile.TemporaryDirectory() as tmp:
   cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
   r=subprocess.run(cmd,cwd=tmp,input=prompt,encoding='utf8',capture_output=True,errors='replace',timeout=360)
  events=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
  items=[e['item'] for e in events if e['type']=='item.completed']
  assert r.returncode==0 and not {x['type'] for x in items}-{'agent_message','reasoning','plan'}
  answer=[x['text'] for x in items if x['type']=='agent_message'][-1]
  dest.write_text(json.dumps(dict(model=model,digest=sha(prompt.encode()),answer=answer,usage=[e['usage'] for e in events if e['type']=='turn.completed']),indent=2))
 packet=read(dest)
 assert packet['digest']==sha(prompt.encode())
 outputs=json.loads(packet['answer'])
 valid=set(re.findall(r'^([a-z]+) =',guide,re.M))
 rows=[None]*len(data)
 for i,j in enumerate(indices):
  ids=outputs.get(str(i+1))
  ok=isinstance(ids,list) and len(ids)<=3 and set(ids)<=valid
  target,q=data[j]
  match=ok and (target.lstrip('!') in ids)==(target[0]!='!')
  rows[j]=dict(case=j+1,target=target,q=q,ids=ids,valid=ok,match=match)
 dest.with_suffix('.scores').write_text(json.dumps(rows,indent=2))
 print(name,model,[sum(r['match'] for r in rows if r['target'].startswith('!')==neg) for neg in [False,True]],sum(r['ids']==[] for r in rows if r['target'].startswith('!')),sum(not r['valid'] for r in rows),flush=True)
if __name__=='__main__':
 for group in ['fresh','held']:
  for m in ['gpt-6.1-sol','gpt-6.2-astra']:run(group,m)
