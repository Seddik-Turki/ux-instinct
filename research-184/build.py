from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import load
prev=Path('../research-180')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
old='Save changed fields per project on close too. Exclude preedit. Restore confirmed edits. Preserve newer drafts across tabs.'
new='Save changed fields on close too. Exclude preedit. IME cancel adopts newer drafts across tabs. Only on conflict keep both drafts selectable on reopen.'
shorten={
 'For prose and chat, isolate native history for these two only. Undo prose then chat, redo both via browser Undo and shortcuts separately.':'For prose and chat, isolate native history for these two only. Undo each, redo both via browser Undo and shortcuts separately.',
 'Use only source-checked postMessage across frames, never use contentDocument.':'Use source-checked postMessage, never use contentDocument.'
}
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 anchor=" return stage+'Then, before finishing, apply this when relevant. '+cue+'Keep the focal point, hierarchy and usable alternatives intact.'"
 assert s.count(anchor)==1
 s=s.replace(anchor,""" if 'Preserve newer drafts across tabs.' in cue and 'outbox' in ids and 'Queue once per project' in cue and not has(r'no (?:drafts?|storage|persistence)|without (?:drafts?|storage|persistence)|do not (?:store|save|persist)|single.tab only|session.only|ephemeral|private mode|never (?:save|persist|store)|disable (?:storage|saving|persistence)',text):
  cue=cue.replace("""+repr(old)+","+repr(new)+""")
  for before,after in """+repr(shorten)+""".items():cue=cue.replace(before,after)
"""+anchor)
 data[n]=s.encode()
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.37 candidate',b'2.17.38 candidate')
q=Path('../research-173/brief.txt').read_text().strip()
data['test_draft_choice.py']=('''import unittest
from package import route
class DraftChoice(unittest.TestCase):
 def test_reopen(self):
  q='''+repr(q)+'''
  h=route.guidance(q,True)
  self.assertIn('both drafts selectable',h)
  self.assertLessEqual(len(h),1450)
  for term in ('No persistence','Do not store drafts','Single tab only','No outbox','Session only','Never save drafts','No storage'):
   self.assertNotIn('both drafts selectable',route.guidance(q+' '+term,True),term)
''').encode()
dest='UX-Instinct-v2.17.38-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
a=load(prev/'release/package/route.py')
b=load(Path('release/package/route.py'))
for i in [108,113,114,119,122,128,139,167,173,177]:
 q=Path('../research-'+str(i)+'/brief.txt').read_text().strip()
 h=b.guidance(q,True)
 orig=a.guidance(q,True)
 print(i,len(h),h!=orig)
 expected=orig.replace(old,new)
 if expected!=orig:
  for x,y in shorten.items():expected=expected.replace(x,y)
 assert h==expected
 if i==173:Path('revised.txt').write_text(h)

