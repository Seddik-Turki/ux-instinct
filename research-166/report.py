from pathlib import Path
import json,hashlib,zipfile,csv
base=Path('../research-163/outputs')
rows=[]
for f in sorted(base.glob('show*.html')):
 for d in [0,1000]:
  r=json.loads(Path(f.stem+'.'+str(d)+'.json').read_text())
  assert r['digest']==hashlib.sha256(f.read_bytes()).hexdigest() and not r['errors'] and not r.get('issue')
  rows.append(dict(app=f.stem,arm=f.stem.split('-')[-1],delay=d,text=r['restored'],sent=r['leaked'],passed=r['pass']))
assert len(rows)==24
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| After typing | Without | 2.17.30 | 2.17.32 |','|---|---:|---:|---:|']
for d,label in [(0,'Immediate close'),(1000,'Wait one second')]:
 table.append('| '+label+' | '+' | '.join(str(sum(r['passed'] for r in rows if r['delay']==d and r['arm']==a))+'/4' for a in ['control','prior','nudge'])+' |')
print(*table,sep='\n')
Path('README.md').write_text("""# Closing an offline tab after typing

In each of the 12 Plinth builds from study 163, go offline and type Mount at 174 at 52 ms per character. Close the tab immediately after the final keyboard operation, or wait one second. Open a fresh tab in the same isolated browser context. Count a pass only if the exact draft appears in the original exhibit and the text does not appear in its conversation.

"""+'\n'.join(table)+"""

One attempt per condition on each build in Edge. Automated tab closure is not an operating system crash. The immediate case includes browser and automation overhead. These checks are exploratory and do not alter the original scores. Reproduce using close.py and report.py with adjacent studies. The [interactive comparison](http://127.0.0.1:48731/163/Review) supports manual testing. Reopen there uses simulated storage, so timing can differ.
""")
with zipfile.ZipFile('Offline-166.zip','w',8) as z:
 for f in Path('.').iterdir():
  if f.is_file() and f.suffix!='.zip':z.write(f)
assert not zipfile.ZipFile('Offline-166.zip').testzip()
