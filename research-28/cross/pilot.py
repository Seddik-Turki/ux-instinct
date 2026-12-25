"""Single explicitly selected inference per invocation. Synthetic inputs only."""
import json,re,sys,tempfile,subprocess,shutil,hashlib,time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'release/package'))
import route
briefs={
 'chat':'Build Blue Hour, a group messenger that works offline for a small cinema. The projection booth, ticket desk and concessions crew coordinate screening times in three channels. Include a connection switch, sample conversations and a message outbox.',
 'doc':'Build Margin, a manuscript editor with inline suggestions for a print magazine. The article is about a night market. The phrase "late stalls" appears in the opening and closing paragraphs. An editor proposes changing the closing occurrence to "lantern stalls". Include a second proposal elsewhere and let the author work on the article.',
 'resume':'Build Plotline, a festival application form for a short film. There are three steps covering film details, screening needs and final review. Applicants can save and resume their application. Include a separate list of entries with two sample drafts.',
 'parts':'Create Alloy, a 3D assembly viewer for an exploded mechanical keyboard switch. Show an amber keycap, stem, coil and housing in original geometry. Include a parts list, object picking, an action to frame a part and an overview action.'
}
base='Return one working, polished offline single-file HTML app, with inline CSS and JavaScript, in a fenced html block. No tools, external assets, network requests, libraries or explanations. Use synthetic content. A browser with localStorage is available. Aim for 3200 output tokens or fewer.\n'
style='Visual direction: editorial art direction, refined type hierarchy, distinctive restrained color, spare and focused. Use the full window. Avoid explanatory marketing copy.\n'
out=root/'pilot'
out.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def run(name,model,arm):
 assert model in ('gpt-6.2-astra','gpt-6.1-sol')
 assert arm in ('draft','control','skill')
 assert sha((root/'UX-Instinct-v2.8.2.zip').read_bytes())=='b1bc06748fb7e9824a1caee9e08ec47c199190ee7a6259317efc8253e593aac6'
 for filename,v in json.loads((root/'manifest.json').read_text())['files'].items():assert sha((root/'release'/filename).read_bytes())==v
 key=name+'-'+model.split('-')[-1]
 dest=out/(key+'-'+arm+'.html')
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
 m=re.search(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,answers[-1],re.I)
 code=(m[1] if m else answers[-1]).strip()
 assert '<script' in code.lower() and '<style' in code.lower()
 dest.write_text(code,encoding='utf8')
 usage=[e.get('usage') for e in events if e['type']=='turn.completed']
 meta=dict(model=model,brief=task,arm=arm,hash=sha(prompt.encode()),output=sha(dest.read_bytes()),seconds=round(time.monotonic()-t,1),usage=usage,topics=args if arm=='skill' else [])
 dest.with_suffix('.json').write_text(json.dumps(meta,indent=2))
 print(len(code),usage,flush=True)
if __name__=='__main__':run(*sys.argv[1:])
