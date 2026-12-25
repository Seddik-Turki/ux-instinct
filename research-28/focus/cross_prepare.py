"""Prepare a counterbalanced second model on common source drafts. No model calls here."""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
dest=root.parent/'cross'
dest.mkdir(exist_ok=True)
out=dest/'pilot'
out.mkdir(exist_ok=True)
def stage(path,source):
 data=source.read_bytes()
 if path.exists():assert path.read_bytes()==data,path
 else:path.write_bytes(data)
for f in ['gallery.py','gallery.template.html','pilot.py','harness.html','visual.py','form_probe.py','collision.py','copy_check.py','review_buttons.py','edit_history.py','orphan.py','test_models.py','manifest.json','UX-Instinct-v2.8.2.zip']:
 stage(dest/f,root/f)
for f in ['stress_chat.py','parts_probe.py','touch.py']:
 stage(dest/f,root.parent/'revision'/f)
for name,digest in json.loads((root/'manifest.json').read_text())['files'].items():
 assert hashlib.sha256((root/'release'/name).read_bytes()).hexdigest()==digest
 (dest/'release'/name).parent.mkdir(parents=True,exist_ok=True)
 stage(dest/'release'/name,root/'release'/name)
mapping={}
for name,old,new in [('chat','sol','astra'),('doc','astra','sol'),('resume','sol','astra'),('parts','astra','sol')]:
 f=root.parent/'revision/pilot'/(name+'-'+old+'-draft.html')
 trial=name+'-'+new
 meta=json.loads(f.with_suffix('.json').read_text())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==meta['output']
 for suffix in ['.html','.json']:stage(out/(trial+'-draft'+suffix),f.with_suffix(suffix))
 mapping[trial]=dict(original=f.name,draft_model=meta['model'],draft_sha=meta['output'],reviser='gpt-6.1-sol' if new=='sol' else 'gpt-6.2-astra')
(dest/'mapping.json').write_text(json.dumps(mapping,indent=2))
print(list(mapping))
