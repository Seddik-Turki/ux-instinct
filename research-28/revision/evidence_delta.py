"""Compile four additional archive references with local source verification."""
from pathlib import Path
import json,gzip,hashlib
root=Path(__file__).resolve().parent
dest=root.parent/'focus'
dest.mkdir(exist_ok=True)
hits=json.loads((root.parent/'studies.local.json').read_text(encoding='utf8'))['hits']
locators=[]
for i in [125,138,339,370]:
 x=hits[i]
 with gzip.open(root.parent.parent/'collection/raw'/x['family']/x['file']) as lines:line=next(l for n,l in enumerate(lines) if n==x['row'])
 r=json.loads(line)
 locators.append(dict(url=r['url'],file=x['file'],row=x['row'],family=x['family'],digest=hashlib.sha256(line).hexdigest()))
(dest/'locators.json').write_text(json.dumps(locators,indent=2))
print([x['url'] for x in locators])
