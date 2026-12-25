from pathlib import Path
import zipfile,hashlib
base=Path('../research-108')
source=base/'UX-Instinct-v2.17.12-candidate.zip'
with zipfile.ZipFile(source) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].replace(b'\r\r\n',b'\n').replace(b'\r\n',b'\n').decode()
start=s.index('  mixed=(')
end=s.index('  if mixed or',start)
s=s[:start]+'  mixed=not detail and not scene and mixed_history(msg,ids)\n'+s[end:]
s=s.replace('def guidance(msg,inline=False,script=None):',Path('activation.py').read_text()+'\ndef guidance(msg,inline=False,script=None):')
assert s.count('|migration|sql|script|python|tests? for')==1
s=s.replace('|migration|sql|script|python|tests? for',r'|migration|sql|script(?! editor\b)|python|tests? for')
data['test_mixed_workflows.py']=b"""import unittest
from package import route
class Workflows(unittest.TestCase):
 def test_radio(self):
  for brief in ['Producers write scripts and revisit previous versions.', 'Each show has editable notes and revision history.', 'Let hosts edit the running order and browse saved versions.']:
   msg='Build a standalone HTML radio workspace. '+brief+' Add chat with offline messages. Use localStorage and two textareas.'
   self.assertIn('Archive current notes',route.guidance(msg,True))
 def test_script_editor(self):
  msg='Create a script editor in HTML with prior revisions of the script, team chat and offline sending. Use localStorage.'
  self.assertIn('Archive current notes',route.guidance(msg,True))
 def test_skip(self):
  for brief in ['Write a script to migrate localStorage records for offline chat.', 'Build a promotional page for a script editor with version history and team chat.', 'Build a script editor with team chat and no version history.', 'Build a photo editor with version history and offline chat.']:
   self.assertNotIn('Archive current notes',route.guidance(brief+' Use localStorage.',True))
"""
for prefix in ('package','ux-instinct/scripts'):
 data[prefix+'/route.py']=s.encode()
for file in ['README.md','INSTALL.md']:
 data[file]=data[file].replace(b'2.17.12 candidate',b'2.17.13 candidate').replace(b'## Concurrent drafts',b'''## Writing workflows

The English inline router recognizes editing tasks described through a writing action, editable content and version history alongside team chat. For example, a producer can write show notes and revisit older versions. The inline check respects explicit read-only constraints. The detailed topic selector is unchanged.

## Concurrent drafts''')
for f in ['brief.txt','proposed.txt','integration.py','routing.py','coverage.py']:
 Path(f).write_text((base/f).read_text(encoding='utf8').replace('[107,108]','[108,110]'),encoding='utf8')
target='UX-Instinct-v2.17.13-candidate.zip'
with zipfile.ZipFile(target,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(target) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(s.encode()).hexdigest())
