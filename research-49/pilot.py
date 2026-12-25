"""Single explicitly selected inference per invocation. Synthetic inputs only."""
import json,re,sys,tempfile,subprocess,shutil,hashlib,time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'release/package'))
import route
briefs=json.loads((root/'briefs.json').read_text(encoding='utf8'))
for file,digest in json.loads((root/'freeze.json').read_text())['files'].items():
 assert hashlib.sha256((root/file).read_bytes()).hexdigest()==digest
base='Return one working, polished offline single-file HTML app, with inline CSS and JavaScript, in a fenced html block. No tools, external assets, network requests, libraries or explanations. Use synthetic content. A browser with localStorage is available. Aim for 4400 output tokens or fewer.\n'
style='Visual direction: editorial art direction, refined type hierarchy, distinctive restrained color, spare and focused. Use the full window. Avoid explanatory marketing copy.\n'
out=root/'pilot'
out.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def direction(name):
 return dict(wing='Visual direction: production call sheet, midnight blue and pale yellow, a dense but spare working console with crisp typography.',liner='Visual direction: modernist record sleeve, paper cream, ink and vermilion, expressive typesetting and abstract cover art.',kinetic='Visual direction: studio catalogue on a light neutral sweep, precise editorial labels, wide uninterrupted stage and restrained tools.')[name]+' Use the full window. No marketing copy.\n'
def draftmodel(name):return 'sol' if name!='liner' else 'astra'
def run(name,model,arm,repeat='0'):
 assert repeat in (('0',) if arm=='draft' else ('1','2'))
 assert model in ('gpt-6.2-astra','gpt-6.1-sol')
 assert arm in ('draft','control','skill')
 assert sha((root/'UX-Instinct-v2.13.7-review.zip').read_bytes())=='25d34bdda6e36b8cb4dbe15fa39681bb754f85d4a7dc2655c80d0f273a9a1211'
 for filename,v in json.loads((root/'manifest.json').read_text())['files'].items():assert sha((root/'release'/filename).read_bytes())==v
 key=name+'-'+model.split('-')[-1]+('' if arm=='draft' else '-r'+repeat)
 dest=out/(key+'-'+arm+'.html')
 if dest.exists():return
 task=briefs[name]
 args=route.deferred(task).split(' checks ')[-1].split(chr(96))[0].split() if route.deferred(task) else []
 checks=route.render([x for x in args if not x.startswith('--')],'--scene' in args,detail=args)[1] if args else ""
 assert checks==route.select(task)[1]
 prompt=base+direction(name)+task
 if arm!='draft':
  draft_key=name+'-'+draftmodel(name)
  original=out/(draft_key+'-draft.html')
  assert sha(original.read_bytes())==json.loads(original.with_suffix('.json').read_text())['output']
  prompt+='\nRevise the draft below to improve its behavior within the existing design. Return the complete file.\n'+original.read_text(encoding='utf8')
  if arm=='skill' and checks:prompt+='\nInteraction pass\n'+checks
 print(key,arm,args,flush=True)
 t=time.monotonic()
 with tempfile.TemporaryDirectory() as tmp:
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
  r=subprocess.run(cmd,cwd=tmp,input=prompt,encoding='utf8',capture_output=True,errors='replace',timeout=380)
 events=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
 items=[e['item'] for e in events if e['type']=='item.completed']
 kinds=set(x['type'] for x in items)
 if 'error' in kinds:
  words=' '.join(str(e.get('message','')) for e in items if e['type']=='error').lower()
  print('Generation error', [k for k in ('usage limit','rate limit','quota','credit','timeout','disconnected','overloaded','unavailable','connection','network','stream') if k in words])
 if kinds-{'agent_message','reasoning','plan'}:raise RuntimeError(kinds)
 answers=[x['text'] for x in items if x['type']=='agent_message']
 if not answers:
  print('Generation unavailable',r.returncode,[(e['type'],str(e.get('message',''))[:110]) for e in events if e['type']=='error'][-2:]);sys.exit(1)
 (out/(key+'-'+arm+'.answer.txt')).write_text(answers[-1],encoding='utf8')
 m=re.search(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,answers[-1],re.I)
 code=(m[1] if m else answers[-1]).strip()
 assert code
 dest.write_text(code,encoding='utf8')
 usage=[e.get('usage') for e in events if e['type']=='turn.completed']
 meta=dict(repeat=int(repeat),model=model,draft=sha(original.read_bytes()) if arm!='draft' else None,brief=task,arm=arm,hash=sha(prompt.encode()),output=sha(dest.read_bytes()),seconds=round(time.monotonic()-t,1),usage=usage,topics=args if arm=='skill' else [])
 dest.with_suffix('.json').write_text(json.dumps(meta,indent=2))
 print(len(code),usage,flush=True)
if __name__=='__main__':run(*sys.argv[1:])






