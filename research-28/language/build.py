from pathlib import Path
import json,hashlib,zipfile,sys,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'context'
sys.path[:0]=[str(root.parent),str(root.parent/'focus'),str(prev)]
import probes,field_cases,unseen
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=prev/'UX-Instinct-v2.9.zip'
assert sha(archive.read_bytes())=='e7ce811b0d6638d902a82406806d65ce44c987967d9061f728288c0b237444ba'
release=root/'release'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
def read(f):return (release/f).read_text(encoding='utf8')
def put(f,s):
 (release/f).write_text(s,encoding='utf8')
 if f not in names:names.append(f)
s=read('package/route.py')
additions=(root/'expressions.py').read_text(encoding='utf8').split('\n',1)[1]
s=s.replace('def plan(prompt,entries=None):',additions+'\ndef plan(prompt,entries=None):')
s=s.replace('def intent(text):','def intent(text):').replace('unexpected|selects? the wrong','unexpected|duplicated|moves? to (?:a |the )?(?:different|wrong)|selects? the wrong')
s=s.replace(" active={h[3] for h in hits}",r""" if has(r'event bus|message broker|message bus|service bus|queue depth|dead.letter queue|pub.sub|kafka|rabbitmq',text) and not has(r'chat|group messages|team inbox|conversations?|messenger|direct messages',text):
  hits=[h for h in hits if h[3] not in {'chat','outbox','correction','forwarding'}]
 active={h[3] for h in hits}""")
s=s.replace('(?:editing|suggestion|suggesting) mode','(?:suggestions?|suggesting) mode').replace(" and has(r'suggestions? mode|suggesting mode',text)",'')
s=s.replace('double posted|double posted','double posted')
for folder in ('package','ux-instinct/scripts'):put(folder+'/route.py',s)
put('INSTALL.md',read('INSTALL.md').replace('v2.9 design-first','v2.9.1 design-first')+'\nThe 2.9.1 selector expands English complaint phrasing and filters messaging infrastructure in the absence of conversation features.\n')
m=probes.load(root)
results=dict(probes=probes.score(m),field=field_cases.run(root),later=unseen.evaluate(root))
(root/'tuning.json').write_text(json.dumps(results,indent=2))
print(results['probes']['errors'])
for name in ['field','later']:print(name,[(r['prompt'],r['keys']) for r in results[name] if not r['passed']])
if '--package' not in sys.argv:raise SystemExit()
assert not results['probes']['errors'] and all(x['passed'] for name in ('field','later') for x in results[name])
put('test_language.py',"""import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Language(unittest.TestCase):
 def test_phrasing(self):
  for q,k in [('Create an editor with suggestion mode','reviewedits'),('Build an intake form for people who finish later','reentry'),('Let people pick selectable parts in a 3D assembly','picking'),('In our team chat a post is duplicated','outbox')]:
   self.assertIn(k,route.select(q)[0])
 def test_exclusions(self):
  for q,k in [('Show failed messages in a dead letter queue','outbox'),('Build a reactive form without a save for later action','reentry'),('Add selectable parts to inventory','picking')]:
   self.assertNotIn(k,route.select(q)[0])
""")
files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 archive=Path(tmp)/'UX-Instinct-v2.9.1.zip'
 with zipfile.ZipFile(archive,'w') as z:
  for k,b in files.items():z.writestr(zipfile.ZipInfo(k),b,compress_type=zipfile.ZIP_DEFLATED)
 target=Path(tmp)/'clean'
 with zipfile.ZipFile(archive) as z:z.extractall(target)
 assert all((target/k).read_bytes()==b for k,b in files.items())
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=target,check=True)
 payload=archive.read_bytes()
 (root/archive.name).write_bytes(payload)
 (root/'manifest.json').write_text(json.dumps(dict(archive=sha(payload),files={k:sha(v) for k,v in files.items()}),indent=2))
 print(sha(payload))
