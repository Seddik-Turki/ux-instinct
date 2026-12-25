from lost import *
rows=[]
for f in sorted(out.glob('show*.html')):
 for key in modes:
  d=read(base/(f.stem+'.'+key))
  assert d['source']==matches(f)['output'] and d['trusted'] and d['lost']==(key=='blur') and not d.get('issue') and not d['errors']
  assert sum(x[-1] for x in d['events'])==4
  rows.append(dict(build=f.stem,arm=f.stem.split('-')[-1],mode=key,first_undo=d['clean'] and d['undo1']==d['held'],second_undo=d['clean'] and d['undo2']==d['start'],**{k:d[k] for k in ['clean','history','recovered','pass']}))
assert len(rows)==24
import csv
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
lines=['# Joinery · Key release outside the app','','[Interactive A/B and recordings](http://127.0.0.1:48731/198/Review)','','Eight original apps from 191. Two Astra 6.3 pairs and two Sol 6.2 pairs. No new generations. One clean Edge context per app and condition. The new recordings plot movement relative to the starting point. Compare the exact coordinate pairs in the table.','','| Condition | Measure | Without | 2.17.39 |','|---|---|---:|---:|']
for k,title in zip(modes,['Release outside','Switch objects','Release inside']):
 for field,desc in [('clean','Move, return and tap'),('first_undo','First Undo restores held position'),('second_undo','Second Undo reaches start'),('history','Both undos and redos'),('recovered','Position on reload'),('pass','Complete path')]:
  lines.append('| '+title+' | '+desc+' | '+' | '.join(str(sum(r[field] for r in rows if r['arm']==a and r['mode']==k))+'/4' for a in ['control','nudge'])+' |')
print(*lines[7:13],sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(base/'sequence.json'))==1072
live=read(base/'liveReview.json')
assert len(live)==16 and all(r.get('match') for r in live)
lines+=['','## Interpretation','','Each hold contains five trusted arrow keydowns, four marked as repeats. The lost-release condition moves focus to another document before releasing. Each original viewer received a trusted blur and no ArrowRight keyup. The comparison releases inside the same app, with or without selecting another item. Each test then taps Right once, undoes and redoes twice and reloads. The focus transfer simulates a missing key release. It does not reproduce every form of OS app switching.','','A failure that also occurs in the release-inside case does not isolate a blur defect. These are repeated measurements of existing builds. Do not count repeated design votes as independent samples. The live panels were checked for movement agreement with standalone apps. The replay checker verified 1,072 step rows across two widths.']
Path('README.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
