from pathlib import Path
import json,sys,subprocess,hashlib,zipfile
root=Path(__file__).resolve().parent
src=root.parent/'research-48/UX-Instinct-v2.13.7-review.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(src.read_bytes())=='25d34bdda6e36b8cb4dbe15fa39681bb754f85d4a7dc2655c80d0f273a9a1211'
with zipfile.ZipFile(src) as z:files={k:z.read(k) for k in z.namelist()}
cards=json.loads(files['package/library.json'])
updates={
'edits':'Keep non-secret edits per record. Under shared lock compare saved vs base revision. Merge disjoint edits or save a conflict copy. Protect other records and new typing on failure. Edit one phrase in two tabs. Close all. Reopen both via UI. Preview without saving. Test zero idle writes.',
'framing':'Fit off-center bounds using aspect, projection and clipping. Keep fitted bounds visible on resize. Check small parts after explosion and precise list selection. Keep orbit pivot and target on reorientation. Stop easing on input. Keep selection and geometry on reset.'}
for c in cards:
 if c['id'] in updates:
  print(c['id'],len(c['text']),len(updates[c['id']]))
  c['text']=updates[c['id']]
for k in ['package/library.json','ux-instinct/scripts/library.json']:
 files[k]=(json.dumps(cards,ensure_ascii=False,indent=2)+'\n').encode()
def append(k,s):files[k]+=('\n'+s+'\n').encode()
append('ux-instinct/references/continuity.md',"""### Verify access after a restart

Repeat conflicting writes in both orders. Give each version a distinct phrase. Close every tab and find each phrase using only the app. A saved copy needs a way back in even when the warning has disappeared. Use an existing history menu or a contextual link when a copy exists. Check storage separately if a phrase is missing. If both exist, check the navigation. If a write disappeared, inspect how the app serializes the full read, comparison and write.

### Preserve fitted views through layout changes

Fit the model, orbit, then narrow the viewport or open a sidebar. Check an edge part and tap its new position. Verify the highlighted geometry and list row. Recalculate fitted bounds with the actual drawing area. Preserve intentional manual zoom and pan. An explicit Fit should bring everything visible back into view.""")
append('test_commands.py',"""class ColdRecovery(unittest.TestCase):
 def test_recovery_and_resize(self):
  for query,checks in [('Build an essay editor with autosave.',('one phrase','Close all','Reopen both via UI','Preview without saving')),('Create a 3D model viewer with fit to view.',('fitted bounds visible on resize','pivot'))]:
   ids,text=route.select(query)
   for token in checks:self.assertIn(token,text)
   self.assertLessEqual(len(text),1450)
""")
for k in ['README.md','INSTALL.md']:
 files[k]=files[k].replace(b'2.13.7',b'2.13.8')
append('README.md','The 2.13.8 candidate adds a same-phrase test after closing every tab and a fitted-view resize check. The previous replay covered 2.13.7 only.')
dest=root/'UX-Instinct-v2.13.8-review.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:z.extractall(root/'release')
for cwd,args in [('release',['-m','unittest','discover']),('.', ['coverage.py']),('.', ['integration.py',dest.name])]:
 subprocess.run([sys.executable,'-X','utf8',*args],cwd=root/cwd,check=True)
(root/'manifest.json').write_text(json.dumps(dict(archive=sha(dest.read_bytes()),files={k:sha(v) for k,v in files.items()}),indent=2))
print(dest.name,dest.stat().st_size,sha(dest.read_bytes()))

