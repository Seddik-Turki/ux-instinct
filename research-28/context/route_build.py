"""Build v2.9 from the frozen 2.8.2 candidate and retest previous prompts."""
from pathlib import Path
import sys,hashlib,zipfile,tempfile,json,subprocess,importlib.util
root=Path(__file__).resolve().parent
prev=root.parent/'focus'
sys.path[:0]=[str(prev),str(root.parent)]
import probes,field_cases
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=prev/'UX-Instinct-v2.8.2.zip'
assert sha(archive.read_bytes())=='b1bc06748fb7e9824a1caee9e08ec47c199190ee7a6259317efc8253e593aac6'
release=root/'release'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
def read(f):return (release/f).read_text(encoding='utf8')
def put(f,s):
 (release/f).write_text(s,encoding='utf8')
 if f not in names:names.append(f)
s=read('package/route.py')
s=s.replace('def plan(prompt,entries=None):',(root/'infer.py').read_text(encoding='utf8')+'\ndef plan(prompt,entries=None):')
s=s.replace('vanish(?:es)?','vanish(?:ed|es)?').replace('cad viewer|mesh viewer','cad (?:viewer|viewport|workspace|assembly)|mesh viewer')
s=s.replace(" active={h[3] for h in hits}",r""" contextual(text,scene,include)
 if has(r'(?:edit|change|remove|delete|correct) (?:a |the )?message (?:shown|displayed|above|below|under|beside|on the|in the header)|(?:system|error|validation|welcome|success|warning|confirmation) message (?:copy|wording|text)',text):
  hits=[h for h in hits if h[3]!='correction']
 active={h[3] for h in hits}""")
for folder in ('package','ux-instinct/scripts'):put(folder+'/route.py',s)
put('INSTALL.md',read('INSTALL.md').replace('v2.8.2 design-first','v2.9 design-first')+'\n## 2.9 contextual selection\n\nThe local selector also checks combinations of app context and actions, such as an unfinished form after refresh or a selected component in a CAD viewport. This is English pattern matching. Briefs can still be ambiguous. Run the preview for surprising results.\n')
put('test_contextual.py',"""import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class IndirectCases(unittest.TestCase):
 def test_action_in_context(self):
  for q,key in [('Build an application form users can save for later','reentry'),('Build a messenger for trains with no signal','outbox'),('Let editors mark up a chapter','reviewedits'),('Create a CAD viewport with a component tree','picking')]:
   self.assertIn(key,route.select(q)[0])
 def test_avoid_unrelated_work(self):
  for q,key in [('Build a resume builder','reentry'),('Create a product picker for a shopping cart','picking'),('Build a product page with suggested products','reviewedits'),('Make a form to edit the message above the button','correction')]:
   self.assertNotIn(key,route.select(q)[0])
""")
r=probes.load(root)
baseline=probes.score(r)
cases=field_cases.run(root)
print('previous misses',baseline['errors'][:6])
print('new misses',[(x['prompt'],x['keys']) for x in cases if not x['passed']])
(root/'results.json').write_text(json.dumps(dict(legacy=baseline,cases=cases),indent=2))
if '--package' not in sys.argv:raise SystemExit()
assert not baseline['errors']
files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 zipfile_path=Path(tmp)/'UX-Instinct-v2.9.zip'
 with zipfile.ZipFile(zipfile_path,'w') as z:
  for k,b in files.items():z.writestr(zipfile.ZipInfo(k),b,compress_type=zipfile.ZIP_DEFLATED)
 target=Path(tmp)/'clean'
 with zipfile.ZipFile(zipfile_path) as z:z.extractall(target)
 assert all((target/k).read_bytes()==b for k,b in files.items())
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=target,check=True)
 payload=zipfile_path.read_bytes()
 (root/zipfile_path.name).write_bytes(payload)
 (root/'manifest.json').write_text(json.dumps(dict(archive=sha(payload),files={k:sha(v) for k,v in files.items()}),indent=2))
 print(sha(payload))
