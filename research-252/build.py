from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-247').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='b7250f65e0a65884bf8b525c0997f495ec209cf1258131f8e2c14c2130da0425'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
before=data.copy()
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.56 candidate',b'2.17.57 candidate')
n='ux-instinct/references/continuity.md'
s=data[n].decode()
for mark,addition in [
('An offline message becomes queued',"""Send offline. Open a second tab before starting the next draft in the first. Reconnect in the second. Return to the writer, close it first, then close the other tab and reopen. Check for one delivered copy and the new private draft in the right project. Repeat with browser Back. On return, reconcile current storage with unsaved edits before writing. A delivery acknowledgement belongs to its queued message ID and must leave later drafts alone."""),
('Open the same item in two tabs.',"""Select a word in the document. Type in chat in another tab of the same project. Return and replace the word without clicking. Undo, redo, save, close both tabs and reopen. Verify the complete document and the unsent chat independently. Repeat with the second tab idle. Skip clean fields on pagehide, even during a final save. Keep the editor mounted when a different field changes. An intact selection or a working Undo stack does not prove that both fields survived.""")]:
 assert s.count(mark)==1
 s=s.replace(mark,addition+'\n\n'+mark)
data[n]=s.encode()
assert {k for k in data if data[k]!=before[k]}=={'README.md','INSTALL.md',n}
dest='UX-Instinct-v2.17.57-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for key,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(key),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
