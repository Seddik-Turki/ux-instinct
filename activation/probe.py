"""Context diagnostics, outside benchmark. No identifier or tools in user message."""
import trial, tempfile, secrets,json
from pathlib import Path
def probe(mode):
 with tempfile.TemporaryDirectory(dir='.') as tmp:
  d=Path(tmp).resolve()
  trial.prep(d,mode)
  code=secrets.token_hex(6)
  if mode=='project':
   with (d/'AGENTS.md').open('a',encoding='utf8') as f:f.write('\nProject verification label '+code+'\n')
  prompt='No tools. From your initially available context, give only the project verification label and the catalog names of skills whose display name or description deals with building interactive web interfaces. If either is absent, write NONE for that part.'
  assert code not in prompt
  answer,info=trial.call(d,prompt)
  return dict(mode=mode,verified_label=code in answer,listed='build-web-interactions' in answer or 'ux-instinct' in answer,reply=answer[:260],items=info['items'])
if __name__=='__main__':
 rows=[]
 for mode in ['project','skill','old','none']:
  r=probe(mode);rows.append(r);print(r,flush=True)
  Path('activation/probes.json').write_text(json.dumps(rows,indent=2))
