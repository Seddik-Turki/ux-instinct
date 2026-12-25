from pathlib import Path
import json,sys,subprocess,hashlib,zipfile
root=Path(__file__).resolve().parent
src=root.parent/'research-50/UX-Instinct-v2.13.8-review.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(src.read_bytes())=='f862ab98b4bdd33fd9a35c92fb7e080cc64b162575112d6a5211d1f3f40d8787'
with zipfile.ZipFile(src) as z:files={k:z.read(k) for k in z.namelist()}
cards=json.loads(files['package/library.json'])
updates={'edits':'Non-secret edits only. Under shared lock check base revision. Merge disjoint edits. Save local as conflict copy, keep remote. Keep other records and new typing. Edit one phrase in two tabs. Close all. Reopen both via UI. Preview without saving. Check distinct texts and zero idle writes.'} 
for c in cards:
 if c['id'] in updates:
  print(c['id'],len(c['text']),len(updates[c['id']]))
  c['text']=updates[c['id']]
for k in ['package/library.json','ux-instinct/scripts/library.json']:
 files[k]=(json.dumps(cards,ensure_ascii=False,indent=2)+'\n').encode()
def append(k,s):files[k]+=('\n'+s+'\n').encode()
append('ux-instinct/references/continuity.md',"""### Compare the two texts

In two tabs replace the same words with different phrases. When edits cannot be merged, keep the stored version intact and save the local work separately. Finish handling that record before the ordinary write path runs. A second ID can still contain a duplicate of the same text. Verify that both phrases are independently readable after reopening and that inspection leaves the primary unchanged. Make clear which version remains active. Repeat with the other writer first.

For offline messages, type a separate draft in another tab after queueing a send. Close both. Reconnect and check for exactly one delivery and the separate draft. Reverse the order. For quote navigation, send identical messages twice, reply to the second, then follow the quote. Return to the exact reply and scroll position.""")
append('test_commands.py',"""class DistinctCopies(unittest.TestCase):
 def test_conflict_pair(self):
  for q in ('Build a translation editor with autosave.', 'Build an editor for essays with autosave.'):
   ids,body=route.select(q)
   for phrase in ('Save local as conflict copy','keep remote','Check distinct texts','Reopen both via UI','Preview without saving'):
    self.assertIn(phrase,body)
   self.assertLessEqual(len(body),1450)
""")
for k in ['README.md','INSTALL.md']:
 files[k]=files[k].replace(b'2.13.8',b'2.13.9')
files['README.md']=files['README.md'].split(b'The 2.13.9 candidate adds')[0].rstrip()
append('README.md','This 2.13.9 candidate asks for distinct conflict texts. The previous application studies used older versions. This wording requires a separate application test.')
dest=root/'UX-Instinct-v2.13.9-review.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:z.extractall(root/'release')
for cwd,args in [('release',['-m','unittest','discover']),('.', ['coverage.py']),('.', ['integration.py',dest.name])]:
 subprocess.run([sys.executable,'-X','utf8',*args],cwd=root/cwd,check=True)
(root/'manifest.json').write_text(json.dumps(dict(archive=sha(dest.read_bytes()),files={k:sha(v) for k,v in files.items()}),indent=2))
print(dest.name,dest.stat().st_size,sha(dest.read_bytes()))


