import json
from pathlib import Path
for f in sorted(Path('survey').glob('*.json')):
 for w,s in json.loads(f.read_text()).items():
  for pane in s['legibility']:
   for a,b in pane['overlap']:
    likely=all(a[k]==b[k] for k in ['owner','label','y','b'])
    print(f.stem,w,'duplicate' if likely else 'review',a['label'][:16],b['label'][:16])
