from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'feedback'
release=root/'release'
archive=prev/'UX-Instinct-v2.10.1.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='8b0f2bd6fa07181e8d7d6e097fafd60d0d9c29f45616280302f57b2f5375bb57'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='dispatch':
  card['text']='Separate scheduled and sent. Show room, time and zone. Reschedule or cancel by job ID. Recheck permissions and delivery races. No closed-tab timer claims. Before every write including drafts, apply only the intended change to latest storage. Test a stale tab sending elsewhere cannot erase new jobs or revive canceled ones.'
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record across switches. Guard writes by ID and revision. Apply changes to latest storage. Test a stale tab editing other records. Preserve all changes and newer typing through save failure, retry and late replies. Reopen and verify.'
s=(release/'package/route.py').read_text(encoding='utf8')
s=s.replace("if e['id'] in {'readstate'", "if e['id'] in {'edits','readstate'")
s=s.replace(" doc=r'manuscript",r""" if has(r'editor|writing app|notes? app|notebook|documents?|journal|forms?|composer|workbook|manuscript|article|chapter|word processor',text):
  if requested(r'auto sav(?:e|ing)|automatic saving|(?:saves?|saving)(?: (?:changes|my work|it|notes))? (?:as (?:i|you|we|users?) type|in the background|automatically|on blur)|background sync|(?:slow|delayed|late|pending|overlapping) saves?|(?:loses?|drops?|lost|overwrites?) (?:my |the )?(?:latest|last|newer) (?:edits?|changes?|characters?|keystrokes?|words?)'):
   include('edits')
 doc=r'manuscript""")
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
 (release/folder/'route.py').write_text(s,encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
### Writes from an older tab

Open two tabs. Schedule in the first and send to another room in the second. Reopen from storage and count both. Repeat with a job present before opening the second tab, then cancel in the first. A later draft save in the second must not resurrect it. Include navigation, clock ticks and startup writes. Prefer a transaction or conditional update against the authoritative revision. A fresh read alone cannot prevent simultaneous writes. Keep canceled and delivered jobs from being replayed by stale clients.

For notes, replace a paragraph in each tab. Try different documents, then the same document. Save while storage is unavailable, continue typing, then retry. An old acknowledgement must not clear newer pending work. Reopen from another tab. Check the actual contents of both records or the offered recovery copy. If a new copy was needed, make its identity clear where the user resumes editing.
""")
with (release/'INSTALL.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('\nVersion 2.10.2 adds stale-tab checks for scheduled jobs and implicit autosave routing.\n')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
class OlderTab(unittest.TestCase):
 def test_saves(self):
  for q in ['Build an editor that saves as you type','Create an offline notebook with background sync','Fix the writing app that loses my last words','Build a document editor with automatic saving']:
   self.assertIn('edits',route.select(q)[0],q)
  for q in ['Build a document editor without autosave','Explain automatic saving in an editor','Build a background sync monitor','Create a static page about delayed saves']:
   self.assertNotIn('edits',route.select(q)[0],q)
 def test_stale(self):
  q='Build a team chat with message search and scheduled messages'
  ids,body=route.select(q)
  self.assertIn('revive canceled',body)
  self.assertIn('findmessage',ids)
  self.assertLessEqual(len(body),1450)
""")

sys.path[:0]=[str(root.parent/k) for k in ['','context','focus','language']]
import probes,field_cases,unseen,guide_probe
guide_data=json.loads((root.parent/'language/guide-results.json').read_text(encoding='utf8'))


guide_data=guide_data['cases']
req=json.loads((release/'requests.json').read_text(encoding='utf8'))
m=probes.load(root)
results=dict(legacy=probes.score(m),field=field_cases.run(root),later=unseen.evaluate(root),guides=guide_probe.score(m,guide_data))
(root/'results.json').write_text(json.dumps(results,indent=2))
print('legacy',results['legacy']['errors'][:4])
for k in ['field','later','guides']:print(k,[i for i,r in enumerate(results[k]) if not r.get('passed',r.get('hit'))])
print('catalog',[(k,m.select(q)[0]) for k,q in req.items() if k not in m.select(q)[0]])


if '--package' not in sys.argv:raise SystemExit()
assert not results['legacy']['errors']
assert all(x.get('passed',x.get('hit')) for k in ['field','later','guides'] for x in results[k])

files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 archive=Path(tmp)/'UX-Instinct-v2.10.2.zip'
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

