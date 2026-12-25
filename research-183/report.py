import sys
sys.path.append('../research-173')
from samples import *
import zipfile
rows=[]
for f in sorted(out.glob('show*.html')):
 samples(f)
 for action in ['cancel','confirm']:
  path=Path(f.stem+'.'+action)
  a=read(path)
  b=read(Path('repeat')/path)
  assert b['source']==a['source'] and not b['errors'] and not b.get('issue')
  for r in (a,b):
   assert r['completed'] and r['changed']['second']=='Remote 427'
  rows.append(dict(name=f.stem,action=action,arm=f.stem.split('-')[-1],safe=a['safe'],inherited=a['inherited'],private=a['private'],passed=a['pass'],repeat=b['pass'],choice=b['alternate'],both=a['both'],remote=a['remote']))
assert len(rows)==16
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Action | Version | Excluded preedit | Recovered remote on cancel or stored both on confirm | Composite | Repeat | Selected alternate |','|---|---|---:|---:|---:|---:|---:|']
for action in ['cancel','confirm']:
 for arm in ['control','nudge']:
  group=[r for r in rows if r['arm']==arm and r['action']==action]
  table.append('| '+action+' | '+('Without' if arm=='control' else '2.17.34')+' | '+' | '.join(str(sum(r[k] for r in group))+'/4' if action=='confirm' or k!='choice' else '—' for k in ['safe','remote' if action=='cancel' else 'both','passed','repeat','choice'])+' |')
print(*table,sep='\n')
assert len(read(Path('sequence.json')))==160
live=read(Path('liveReview.json'))
assert len(live)==16 and all(r['typed'] and not r['overflow'] for r in live)
Path('README.md').write_text("""# Waxwing · Two tabs editing one draft

[Open comparison](http://127.0.0.1:48731/183/Review)

The eight original apps from 173 run offline in Edge. Begin composing in one tab. In a second tab replace the same album draft. Cancel or confirm in the first tab. Close the second then the first. Open a fresh tab and inspect the draft. Repeated in fresh contexts on the same builds. The replay shows the first measurement.

"""+'\n'.join(table)+"""

Composite requires inheritance of the initial draft, uninterrupted composition, no sampled preedit in storage, no observed send, and either the newer draft on cancel or both text fragments in storage on confirm. Fragments could be in history. Only the final column demonstrates selecting a second version via a visible select in the repeat. Other recovery paths could exist. The alternative was selected in one build. The apps were generated for an earlier brief and were never prompted for this scenario.

Edge CDP marks the composition end event untrusted. This simulation does not cover every real IME. One editor replaced its input and discarded the audit array. We repeated that probe with event logging independent of the element. An initial navigation timeout in the repeat was also rerun. Original app files are unchanged. Live previews are independent. Both widths passed 160 replay row checks in total, 16 live typing checks and disposable ballot tests.

Reproduce with neighboring folders available. Use probe.py and repeat.py with the desired model and arm substring, compare.py for the page, then check_sequence.py, ballot_test.py, live.py Review and report.py.
""",encoding='utf8')
with zipfile.ZipFile('Waxwing-183.zip','w',8) as z:
 for f in [*Path('.').iterdir(),*Path('repeat').iterdir()]:
  if f.is_file() and f.suffix not in ['.zip','.initial']:z.write(f)
assert not zipfile.ZipFile('Waxwing-183.zip').testzip()
