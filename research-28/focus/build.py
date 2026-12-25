"""Rebuild the focused follow-up from the frozen 2.8.1 package."""
from pathlib import Path
import hashlib,gzip,sys,subprocess,zipfile,json,tempfile
root=Path(__file__).resolve().parent
archive=root.parent/'revision/UX-Instinct-v2.8.1.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='3f815c469a0cfed59703bc025a5d19d92f2126fca963e04f0efddb845ce12786'
release=root/'release'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
def read(f):return (release/f).read_text(encoding='utf8')
def put(f,s):
 (release/f).write_text(s,encoding='utf8')
 if f not in names:names.append(f)
notes=(root/'notes.template.md').read_text(encoding='utf8')
locators=json.loads((root/'locators.json').read_text())
assert len({x['url'] for x in locators})==4
for i,x in enumerate(locators):
 with gzip.open(root.parent.parent/'collection/raw'/x['family']/x['file']) as lines:line=next(l for n,l in enumerate(lines) if n==x['row'])
 assert sha(line)==x['digest'] and json.loads(line)['url']==x['url'] and f'@{i}@' in notes
 notes=notes.replace(f'@{i}@',x['url'])
put('ux-instinct/references/decisions.md',notes)
put('ux-instinct/SKILL.md',read('ux-instinct/SKILL.md').replace('[message corrections,','[undoing review decisions, conflicting saves and orientation](references/decisions.md), [message corrections,'))
put('SOURCES.md',read('SOURCES.md')+'\n[2.8.2 trial follow-up](ux-instinct/references/decisions.md) connects four more abstracts with local browser findings.\n')
put('INSTALL.md',read('INSTALL.md').replace('v2.8.1 design-first','v2.8.2 design-first')+'\n## 2.8.2 review and recovery\n\nCheck that undo restores reversible decisions. Verify offered conflict actions work and notices leave controls reachable. The selection limits are unchanged.\n')
a=json.loads(read('package/library.json'))
by={x['id']:x for x in a}
by['reviewedits']['text']='Anchor to a document range through insertions and duplicate text. Flag a lost target. Identify who changed what and where. Accept only the chosen suggestion. For reversible review, undo and redo text, anchor and proposal status together. Preserve unrelated typing and return focus.'
by['reentry']['text']='Restore eligible non-secret work by account and record, including the unfinished step and field. Never replay submissions. Check newer revisions and storage failure. Keep both edits. Complete the offered recovery, e.g. save a fresh copy and reopen it. Keep notices clear of Save.'
by['edits']['text']='Keep non-secret edits per record across switches. Guard writes by ID and revision. Preserve changes to other records from another tab. Retain failed input, coalesce repeats and reconcile uncertain saves before retry.'
by['versions']['text']='Compare local, base and saved revisions. Recheck at commit. Cancel without loss. Keep recovery until durably saved. Follow each offered resolution through reopening the result. Show only working actions and leave controls usable during a warning.'
by['toast']['text']='Announce results without taking focus. Avoid duplicate notices. Keep recovery available. A notice must not cover controls or block clicks. Pause timed dismissal on hover and focus. Keep actionable errors available until resolved.'
by['framing']['extra']='For precise orientation, check front and top against an existing asymmetric landmark. Respect explicit overview behavior.'
for folder in ('package','ux-instinct/scripts'):put(folder+'/library.json',json.dumps(a,ensure_ascii=False,indent=2)+'\n')
put('test_decisions.py',"""import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Decisions(unittest.TestCase):
 def test_whole_action(self):
  for q,checks in [
   ('Make a manuscript editor with inline suggestions',['proposal status','duplicate text']),
   ('Create an application form with drafts that users can save and resume',['reopen it','other records','clear of Save']),
   ('Build a document editor with version history',['reopening']),
   ('Add a toast after an upload',['block clicks']),
   ('Build an assembly viewer with a navigation cube',['asymmetric landmark'])]:
   with self.subTest(prompt=q):
    ids,body=route.select(q)
    for part in checks:self.assertIn(part,body)
    self.assertLessEqual(len(body),1450)
    self.assertLessEqual(len(ids),4)
""")
files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 archive=Path(tmp)/'UX-Instinct-v2.8.2.zip'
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
