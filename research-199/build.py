from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-196').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2b8f0d566658bd70e3535d374e8d300629a3368ad0649e51eb5db8bf4589a645'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
anchor="  cue=cue.replace('If both are open, use one titled srcdoc iframe each.', 'Use one titled srcdoc iframe each per project.')"
assert s.count(anchor)==1
s=s.replace(anchor,"""  cue=cue.replace('If both are open, use one titled srcdoc iframe each. ', '')
  cue=cue.replace('For prose and chat, isolate native history for these two only.', 'For prose and chat, isolate native history for these two only. Both get one titled srcdoc iframe each per project. Keep mounted on switch.')
  cue=cue.replace('Check delivery after two reconnects.', 'Verify two reconnects.').replace('Keep controls and totals clear at short heights.', 'At short heights check controls and totals.').replace('Check scripts parse, editors open and 320px fit.', 'Check scripts parse, editors open, 320px fit.').replace('Type again without clicking.', 'Type without clicking.').replace('Check self.origin. Use direct Send click handlers.', 'Check self.origin. Bind direct Send click.').replace('On successful Send', 'On Send success').replace('Only on conflict keep both drafts selectable on reopen.', 'Only on conflict, both drafts selectable on reopen.').replace('Use Alt+Up/Down for keyboard moves on handles.', 'Alt+Up/Down keyboard moves on handles.')""")
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=s.encode()
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.41 candidate',b'2.17.42 candidate')
data['INSTALL.md']=data['INSTALL.md'].replace(b'Mount only active editors as needed. When leaving a chapter, flush committed changes before teardown. Preserve per-project history where possible.',b'Mount each editor on first use. In small demos, hide inactive editors in place and remove them from the tab order. Recreating them from saved text loses native Undo. Test editing prose then chat, undo prose first, then switch projects and back and check each history again. Large workspaces should use scoped editor state with bounded resources.')
data['test_mounted.py']=('''from package import route
import unittest
class Retention(unittest.TestCase):
 def test_local(self):
  for brief in '''+repr([Path('../research-'+str(n)+'/brief.txt').read_text() for n in [189,193,197]])+''':
   s=route.guidance(brief,True)
   self.assertIn('Both get one titled srcdoc iframe each per project. Keep mounted on switch.',s)
   self.assertLessEqual(len(s),1450)
''').encode()
dest='UX-Instinct-v2.17.42-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
