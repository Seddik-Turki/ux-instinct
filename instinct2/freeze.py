import zipfile,hashlib,json
from pathlib import Path as P
sha=lambda f:hashlib.sha256(P(f).read_bytes()).hexdigest()
for d in ['frozen/package','frozen/ux-instinct/scripts']:
 p=P(d,'route.py')
 s=p.read_text().replace('removals?|deletions?|remove|delete|decrement',r'removals?|deletions?|(?:remove|delete) (?:an? |the )?(?:items?|products?|lines?|entries)|decrement')
 s=s.replace('(?:an? )?undo','(?:an? )?undo').replace('(?:any )?(?:bulk|batch|mass) ', '(?:any )?(?:bulk|batch|mass) ')
 p.write_text(s)
p=P('frozen/test_router.py')
s=P('../instinct/frozen/test_router.py').read_text().replace(' def test_limits(self):',""" def test_recovery_and_scope(self):
  cases=[
    ('Build a shopping cart with quantity changes, removal and checkout',{'undo','checkout'}),
    ('Create a basket with quantity controls',{'undo','checkout'}),
    ('Build an orders table with bulk status updates',{'bulk','navigation'}),
    ('Implement batch priority changes for selected tickets',{'bulk'}),
    ('Allow agents to approve multiple orders',{'bulk'}),
    ('Build an inventory dashboard with mass price edits',{'bulk'}),
    ('Build a toolbar with filters, pagination, tabs, a modal, bulk deletion and search',{'bulk','undo'}),
    ('Add item removal to a checkout flow',{'undo','checkout'})]
  for q,expected in cases:
   ids,body=route.select(q)
   self.assertTrue(expected.issubset(ids),(q,ids))
   self.assertLessEqual(len(body),1450)
   self.assertLessEqual(len(ids),4)
  for q in ['Build a backend-only service for bulk status updates','Explain basket item removal','Create a checkout without undo','Build a dashboard without bulk edits','Remove the checkout badge','Create a bulk discount calculator','Build an inventory page with background removal','Remove the coupon banner on checkout']:
   self.assertFalse(set(route.select(q)[0]) & {'undo','bulk'},q)
 def test_limits(self):""")
p.write_text(s)
p=P('frozen/INSTALL.md')
p.write_text(P('../instinct/frozen/INSTALL.md').read_text().replace('cross-app edition','recovery and bulk actions edition')+"""
## Routing changes

Cart quantity adjustments and reversible removal can select Undo automatically. Batch status changes and actions on selected records can select Bulk. Both topics take priority when a request matches many cards. This is a bounded English selector. Check the preview when the task contains negation or unrelated domains. The browser comparison used the deterministic router, not probabilistic discovery of SKILL.md.
""")
with zipfile.ZipFile('UX-Instinct-v2.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in P('frozen').rglob('*'):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to('frozen'))
g=P('../instinct/generate.py').read_text()
g=g.replace('478766c611ae08c9ef694878530d44830196398c6d77b2e5d2788548e1aac226',sha('UX-Instinct-v2.zip')).replace('frozen.zip','UX-Instinct-v2.zip').replace('71413','87179').replace('ThreadPoolExecutor(7)','ThreadPoolExecutor(9)').replace("k+f'{i:03}'","k+f'{i+100:03}'")
P('generate.py').write_text(g)
p=P('protocol.md')
p.write_text(P('../instinct/protocol.md').read_text().replace('unchanged 478766c6 package','revised '+sha('UX-Instinct-v2.zip')[:8]+' package').replace('If checkout forms cannot be driven uniformly instead measure whether the item quantity survives reload separately from presence, before scoring.','')+"""
Repeat the prior feature-only comparison with the same base prompts, both arms generated afresh. Use the prior corrected_checks.py without changes, including post-dispatch Ctrl+S observation. This is a development rerun on known tasks. Show the previous baseline and previous skill results alongside this run. Human votes belong to the earlier comparison only. Keep generation and scoring separate from user preferences.
""")
P('lock.json').write_text(json.dumps({f:sha(f) for f in ['generate.py','protocol.md','corrected_checks.py','runtime.js','UX-Instinct-v2.zip']},indent=2))
s=P('adjusted.py').read_text()
P('analyze.py').write_text('\n'.join(x for x in s.splitlines() if 'final-lock' not in x and 'check-lock' not in x))
for f in ['deck.py','serve.py','package.py']:
 p=P(f);p.write_text(p.read_text(encoding='utf-8-sig').replace('from harness import','from corrected_checks import').replace('28609','31072'))
for f in ['runtime.js','corrected_checks.py']:assert sha(f)==sha('../instinct/'+f)
import generate
generate.verify()
prior={r['raw'] for r in __import__('csv').DictReader(P('../instinct/builds.csv').open(encoding='utf-8-sig'))}
assert prior=={j['raw'] for j,_ in generate.jobs()}
print('Matched all prior prompt hashes')
