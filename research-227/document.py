from pathlib import Path
import csv,zipfile,json
from statistics import median
rows=list(csv.DictReader(open('results.csv')))
assert len(rows)==8
lines=['# Kiln · Ceramics booth layout','', '[Open the comparisons](http://127.0.0.1:48731/227/Review) · [Protocol](protocol.md) · [Measurements](results.csv) · [Usage](usage.csv)','',
'Start with the vase on the canvas. Press Right, Left, Undo and Redo. Repeat after selecting the urn in the inventory. For a harder test, hold Right while switching which piece is selected.','',
'| Check | Without | 2.17.50 |','|---|---:|---:|']
for key,title in [('coldpass','Direct click and opposite arrows'),('coldhistory','Direct click with Undo and Redo'),('priorhistory','Switch from urn to vase on the canvas, move and undo/redo'),('list','Inventory arrows'),('retargetHistory','Ignore stale repeats after selection and keep history'),('lateReopen','Finish drag with held key, undo/redo and reload'),('touch','Cancel touch, drag again and undo/redo'),('horizontal','Horizontal movement in four views'),('vertical','Vertical movement in four views'),('keyblurpass','Lose keyup on blur, new movement with history and reload'),('anyViewAlert','Overlay contrast warning in at least one view, lower is better')]:
 counts=[sum(r[key]=='True' for r in rows if r['arm']==arm) for arm in ['control','nudge']]
 lines.append(f'| {title} | {counts[0]}/4 | {counts[1]}/4 |')
lines+=['','## Scope and verification','',
'One synthetic brief, two generations per arm from each of Astra 6.3 and Sol 6.2. No additional design skill. The assisted prompt received 1,443 characters from the automatic inline hook. This tests routed guidance. Independent skill discovery and aesthetic preference remain unmeasured.',
'',
'Median uncached input was 4,203.5 tokens without and 9,313 with guidance. Median output was 13,019.5 and 17,347.5 tokens. The assisted builds logged two failed tool commands. Tool use and cache hits vary.',
'',
'Coordinates come from the live inventory. Visible direction estimates use blue pixels. For the first assisted Sol app the initial 390-pixel touch landed on the edge of the neck at (255,421) and failed to move the vase. The measured body center at (262,439) worked. The original attempt remains in .touch.initial. Counting the first attempt alone gives 3/4 for assisted touch. Initial browser timeouts are also retained separately. Only navigation and reload allowances changed.',
'',
'Canvas label bounds and contrast checks cover sampled states only. Use the gallery to judge readability. The automated review compares 3,376 replay rows and 16 live inventory responses across 390 and 1280 pixels. The ballot test uses a separate server.']
Path('README.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
with zipfile.ZipFile('Kiln-227.zip','w',8) as z:
 for folder in ['.','outputs','fix']:
  for f in Path(folder).iterdir():
   if f.is_file() and f.suffix not in ['.zip','.attempt','.log'] and 'vote' not in f.name.lower():z.write(f)
assert not zipfile.ZipFile('Kiln-227.zip').testzip()
