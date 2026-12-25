import sys,zipfile
sys.path.append('../research-181')
from samples import *
rows=[]
for f in sorted(out.glob('show*.html')):
 samples(f)
 row=dict(app=f.stem,arm=f.stem.split('-')[-1])
 for key in ['front','top','tab']:
  v=read(Path(f.stem+'.'+key))
  assert v['source']==matches(f)['output'] and not v.get('issue') and not v['errors']
  row[key]=int(v['pass'])
  if key=='tab':
   row['history']=int(v['history'])
   row['tabs']=v['tabs']
   row['reachable']=int(v['reachable'])
  else:
   row[key+'View']=int(v['view'])
   row[key+'Correct']=sum(x['correct'] for x in v['results'])
 rows.append(row)
assert len(rows)==12
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Interaction | Without | 2.17.35 | 2.17.37 |','|---|---:|---:|---:|']
for key,label in [('front','All four directions and returns from audience'),('topView','View change detected'),('top','Overhead change then all directions and returns'),('reachable','Piano reachable with Tab'),('tab','Tab, Enter, Right and focus retained'),('history','Same sequence followed by Undo and Redo')]:
 table.append('| '+label+' | '+' | '.join(str(sum(r[key] for r in rows if r['arm']==a))+'/4' for a in ['control','prior','nudge'])+' |')
print(*table,sep='\n')
assert len(read(Path('sequence.json')))==576
for page in ['Review','Revision']:
 live=read(Path('live'+page+'.json'))
 assert len(live)==16 and all(x.get('match') for x in live)
Path('README.md').write_text("""# Limelight · Arrow direction and keyboard access

[Without vs revised](http://127.0.0.1:48731/190/Review) · [Earlier vs revised](http://127.0.0.1:48731/190/Revision)

Tested all twelve original stage planners from 181 on desktop in Edge. Select the blue piano. Tap each arrow four times and reverse it with four opposite taps. Verify that only the piano moves, the dominant direction matches the arrow and the world coordinates return to the starting point. Repeat after clicking the overhead camera control. In a separate fresh tab use Tab only to reach the piano. Activate with Enter and tap Right. Check focus, Undo and Redo.

"""+'\n'.join(table)+"""

The blue pixel median is estimated from a two-pixel grid over the canvas. The expected axis must dominate and move at least four pixels. The return allows three pixels of variation. This is an approximate measurement for these scenes, where the piano is the dominant blue object. A changed image after a camera click is a proxy for switching views. One button with an ID shared by its SVG symbol did not switch. No overhead conclusion can be drawn for that app. One control moved correctly but lost focus on the prop button.

The two comparisons have 576 checked replay rows and 32 live panels. The recorded screen deltas come from standalone apps at desktop size, independent of preview size. Two builds per model and condition, all historical. Keep neighboring folders available for reproduction.
""",encoding='utf8')
with zipfile.ZipFile('Limelight-190.zip','w',8) as z:
 for f in Path('.').iterdir():
  if f.is_file() and f.suffix!='.zip':z.write(f)
assert not zipfile.ZipFile('Limelight-190.zip').testzip()
