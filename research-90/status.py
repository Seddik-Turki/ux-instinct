from pathlib import Path
import json
for f in Path('outputs').glob('*.json'):
 d=json.loads(f.read_text())
 print(f.stem,[k for k,v in d.items() if v is True],str(d['pending']['events'][-1])[:60],repr(d['visible'][:14]))
