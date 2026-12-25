from pathlib import Path
import json,csv,zipfile,urllib.request
with open('intervention.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['app','msHeld','firstTabBeforeRelease','sentA','sentB','draftAfterReopen','stable','correctOutcome'])
 files=list(Path('outputs').glob('*.intervene'))
 assert len(files)==8
 for f in sorted(files):
  d=json.loads(f.read_text())
  assert d['valid'] and not d['errors'] and d['before'][0][1]=='Saffron 681'
  events=d['event']
  assert any(x[0]=='click' for x in events)
  w.writerow([f.stem,round(next(x[1] for x in events if x[0]=='pointerup')-events[0][1]),d['during'][0][1],*d['moon'][2:],d['moon'][1],d['during'][0][1]=='Saffron 681',d['correct']])
p=Path('results.py')
s=p.read_text().replace("'README.md','results.csv',","'README.md','results.csv','intervention.csv','intervene.py','finish.py','routing.py','wording.json','wording-before.json',")
exec(compile(s,'results.py','exec'))
for f in [Path('Version-history-107.zip'),Path('UX-Instinct-v2.17.11-candidate.zip')]:
 with zipfile.ZipFile(f) as z:assert not z.testzip() and all('votes.sqlite' not in k for k in z.namelist())
 print(f,f.stat().st_size)
index=urllib.request.urlopen('http://127.0.0.1:48731/').read().decode()
for n in [103,104,106,107]:
 for page in ['Review','Revision']+(['Original'] if n==107 else []):
  slug=f'{n}/{page}'
  assert slug in index
  html=urllib.request.urlopen('http://127.0.0.1:48731/'+slug).read()
  assert b'submitVote' in html
print('9 live galleries')
