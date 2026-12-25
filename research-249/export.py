from pathlib import Path
import sys,json
n=int(sys.argv[1])
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from preview import *
data={}
for f in sorted(out.glob('show*.html')):
 meta=matches(f)
 assert f.stem.split('-')[1:]==[meta['model'].split('-')[-1],meta['arm']]
 data[f.stem]=[meta['model'],preview(f)]
assert len(data)==8
(lab/f'previews-{n}.json').write_text(json.dumps(data))
