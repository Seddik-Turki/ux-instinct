"""Single explicitly selected inference per invocation. Synthetic inputs only."""
import json,re,sys,tempfile,subprocess,shutil,hashlib,time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'release/package'))
import route
briefs={'dispatch': 'Build Cue, a backstage team chat for a theater company. The three channels are Stage, Sound and Wardrobe. Include a show-week conversation archive, message search, scheduling messages for later and a scheduled list. Stage and Sound both contain a message reading exactly “House opens at seven” among their other posts. Use local data and a simulated clock for the production week.', 'museum': 'Build Cutaway, a 3D viewer for a small exhibition. Show an original modular display stand with two shelves, each holding two different objects. Include a scene tree, entity picking, camera controls and Fit All. The curator can toggle visibility for each object. Use real geometric projection and no libraries.', 'notes': 'Create Proof, a writing workspace for field notes on textile techniques. Include a list of notebooks, an editor with file recovery from snapshots, and sync history. Populate three notes with multiple past versions. Two notes have the same title in separate notebooks.'}
base='Return one working, polished offline single-file HTML app, with inline CSS and JavaScript, in a fenced html block. No tools, external assets, network requests, libraries or explanations. Use synthetic content. A browser with localStorage is available. Aim for 3200 output tokens or fewer.\n'
style='Visual direction: editorial art direction, refined type hierarchy, distinctive restrained color, spare and focused. Use the full window. Avoid explanatory marketing copy.\n'
out=root/'pilot'
out.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def run(name,model,arm):
 assert model in ('gpt-6.2-astra','gpt-6.1-sol')
 assert arm in ('draft','control','skill')
 assert sha((root/'UX-Instinct-v2.10.6.zip').read_bytes())=='a967da78b49251d54289208aea0b4c24c049dc5cc4d15823aa0fc99091954d4e'
 for filename,v in json.loads((root/'manifest.json').read_text())['files'].items():assert sha((root/'release'/filename).read_bytes())==v
 key=name+'-'+model.split('-')[-1]
 dest=out/(key+'-'+arm+'-retry.html')
 if dest.exists():return
 task=briefs[name]
 args=route.deferred(task).split(' checks ')[-1].split(chr(96))[0].split()
 checks=route.render([x for x in args if not x.startswith('--')],'--scene' in args,detail=args)[1]
 assert checks==route.select(task)[1]
 prompt=base+style+task
 if arm!='draft':
  original=out/(key+'-draft.html')
  assert sha(original.read_bytes())==json.loads(original.with_suffix('.json').read_text())['output']
  prompt+='\nRevise the draft below to improve its behavior within the existing design. Return the complete file.\n'+original.read_text(encoding='utf8')
  if arm=='skill':prompt+='\nInteraction pass\n'+checks
 assert sha(prompt.encode())==json.loads((out/'museum-astra-skill.json').read_text())['hash']
 print(key,arm,args,flush=True)
 t=time.monotonic()
 with tempfile.TemporaryDirectory() as tmp:
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',tmp,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
  r=subprocess.run(cmd,cwd=tmp,input=prompt,encoding='utf8',capture_output=True,errors='replace',timeout=380)
 events=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
 items=[e['item'] for e in events if e['type']=='item.completed']
 kinds=set(x['type'] for x in items)
 if kinds-{'agent_message','reasoning','plan'}:raise RuntimeError(kinds)
 answers=[x['text'] for x in items if x['type']=='agent_message']
 if not answers:
  print('Generation unavailable',r.returncode,[(e['type'],str(e.get('message',''))[:110]) for e in events if e['type']=='error'][-2:]);sys.exit(1)
 (out/'museum-retry-answer.txt').write_text(answers[-1],encoding='utf8')
 m=re.search(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,answers[-1],re.I)
 code=(m[1] if m else answers[-1]).strip()
 assert '<script' in code.lower() and '<style' in code.lower()
 dest.write_text(code,encoding='utf8')
 usage=[e.get('usage') for e in events if e['type']=='turn.completed']
 meta=dict(model=model,brief=task,arm=arm,hash=sha(prompt.encode()),output=sha(dest.read_bytes()),seconds=round(time.monotonic()-t,1),usage=usage,topics=args if arm=='skill' else [])
 dest.with_suffix('.json').write_text(json.dumps(meta,indent=2))
 print(len(code),usage,flush=True)
if __name__=='__main__':run(*sys.argv[1:])






