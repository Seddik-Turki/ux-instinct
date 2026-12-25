from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-140')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
anchor=" return stage+'Then, before finishing, apply this when relevant. '+cue+"
assert src.count(anchor)==1
extra=''' if prose_list(text) and not has(r'textareas?',text) and standalone and plain:
  cue=cue.replace('Scope undo and redo to the focused field and project, even with empty history. Keep native typing, selection and IME composition. Switch projects mid-draft and return. Never mix fields or revive a sent message with undo. Keep unsent edits on failure. Only clear the sent revision after success. ', 'Keep native typing, selection and IME. Scope undo and redo to the focused field and project, even with empty history. Switch mid-draft and return. On success replace only the matching composer and rebind handlers. Never revive a sent message. Preserve failed and newer drafts. ')
  cue=cue.replace('Type in both. Undo prose then chat. Redo both. Check focus and values via browser Undo and shortcuts separately.', 'Undo prose then chat, redo both via browser Undo and shortcuts separately.')
  cue=cue.replace('If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument.', 'If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument. Check self.origin in srcdoc. Use direct Send click handlers.')
  cue=cue.replace('Save only changed fields by project, including on close. Exclude IME preedit. Recover confirmed text on reopen without overwriting a newer draft in another tab.', 'Save changed fields per project on close too. Exclude preedit. Restore confirmed edits. Preserve newer drafts across tabs.')
  cue=cue.replace('With offline banners visible, click Send at its center. Keep footers clear of controls and totals at short heights.', 'Offline, click Send at its center. Verify delivery on reconnect. Keep controls and totals clear at short heights.')
'''
src=src.replace(anchor,extra+anchor)
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.26 candidate',b'2.17.27 candidate')
data['test_delivery_boundary.py']=('''import unittest
from package import route
class Delivery(unittest.TestCase):
 def test_checks(self):
  q='''+repr(Path('../research-139/brief.txt').read_text())+'''
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for word in ['direct Send click','self.origin','rebind handlers','newer drafts','source-checked']:
   self.assertIn(word,h)
  self.assertNotIn('srcdoc',route.guidance(q+' No iframes.',True))
''').encode()
dest='UX-Instinct-v2.17.27-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
rows=run(load(Path('release/package/route.py')),cases+examples)
Path('after.json').write_text(json.dumps(rows,indent=2))
print('misses',[(i,x['topics']) for i,x in enumerate(rows) if x['active']!=x['want']])
def hook(p,q):
 r=subprocess.check_output([sys.executable,str(p),'hook-inline'],input=json.dumps({'prompt':q}),encoding='utf8')
 return json.loads(r)['hookSpecificOutput']['additionalContext']
for study in [108,113,114,119,122,128]:
 prompt=Path('../research-'+str(study)+'/brief.txt').read_text().strip()
 h=hook(Path('release/package/route.py'),prompt)
 assert hook(Path('release/ux-instinct/scripts/route.py'),prompt)==h
 if study in [122,128]:
  assert 'native number inputs' in h and len(h)<=1450
  Path('revised.txt').write_text(h)
 else:assert hook(prev/'release/package/route.py',prompt)==h,study
 print(study,len(h))







