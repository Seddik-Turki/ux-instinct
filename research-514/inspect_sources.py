from pathlib import Path
import json,gzip,re,hashlib
rows=json.loads(Path('camera.json').read_text())
for i in [23,26,34,39,51]:
 r=rows[i]
 s=json.loads(gzip.open(Path('../collection/raw')/r['source'],'rb').readlines()[r['line']-1])['text']
 assert hashlib.sha256(s.encode()).hexdigest()==r['digest']
 print(i,r['url'])
 for m in list(re.finditer('aspect ratio|focus (?:on |the )?(?:selection|selected|object)|framingbehavior|fit (?:the )?(?:viewport|scene|camera|model)|camera-reset|camera.position|bounding box',s,re.I))[:3]:
  print(' '.join(s[max(0,m.start()-30):m.end()+105].split()))
