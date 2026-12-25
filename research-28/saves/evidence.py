from pathlib import Path
import re,json,gzip,hashlib
base=Path(__file__).resolve().parents[1]
index=json.loads((base/'language/guide-index.local.json').read_text(encoding='utf8'))
for n in [69,73,183,184,248]:
 row=index[n]
 with gzip.open(base.parent/'collection/raw'/row['family']/row['file']) as f:line=next(b for i,b in enumerate(f) if i==row['row'])
 assert hashlib.sha256(line).hexdigest()==row['digest']
 data=json.loads(line)
 s=re.sub(r'\s+',' ',re.sub('<[^>]+>','',data['text']))
 print(n,s[:380],re.findall(r'.{0,38}(?:remote|synchro|autosave|conflict|draft|local copy|discard).{0,65}',s,re.I)[-3:])

