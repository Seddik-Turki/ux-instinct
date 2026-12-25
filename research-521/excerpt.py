import gzip,json,re,itertools
from pathlib import Path
for i,r in enumerate(json.load(open('archive.json'))):
 if i not in [6,7,9,10,11,19,27,28]:continue
 x=json.loads(next(itertools.islice(gzip.open(Path('../collection/raw')/r['path']),r['line']-1,None)))
 print(i,r['url'])
 for m in list(re.finditer(r'caret|insertion point|scroll|textarea',x['text'],re.I))[:2]:print(' '.join(x['text'][max(0,m.start()-48):m.end()+75].split()))
from collections import Counter
print(Counter((x['book'],x['field']) for x in json.load(open('../research-520/matches.json')) if x['field']=='title'))
