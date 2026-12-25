import gzip,itertools,json,hashlib
from pathlib import Path
rows=json.load(open('sources.json'))
for i in [71,78,174,255,266,304]:
 r=rows[i]
 s=json.loads(next(itertools.islice(gzip.open(Path('../collection/raw')/r['path']),r['line']-1,None)))['text']
 assert hashlib.sha256(s.encode()).hexdigest()==r['sha']
 j=r['at']
 print(i,r['url'], ' '.join(s[max(0,j-90):j+355].split()))



