from pathlib import Path
exec(Path('../research-214/build.py').read_text().split("for n in ['README.md'")[0].replace('research-211','research-214').replace('3a86829900cf1e80d96858e98934055787fa1970a5950974445c71f8884cbae9','9541bbbca413424394486f04964e3ae0278c946b276a9dd0caf867a1eb7caf36'))
for n in ['README.md','INSTALL.md']:change(n,'2.17.47 candidate','2.17.48 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 a='  body=body.replace(anchor,extra+anchor,1)'
 change(n,a,a+"""
 if anchor in cue and 'Queue once per project' in cue and 'localstorage' in msg.lower():
  candidate=body.replace('Switch mid-draft and return.', 'Switch away and back.').replace(anchor,'Queue before await. '+anchor,1)
  if len(candidate)<=LIMIT:body=candidate""")
change('ux-instinct/references/continuity.md','## Conversations','''## Conversations

For a local outbox, persist the submitted revision and give the user an empty focused composer before waiting for delivery. Keep the original if storage fails. Hold delivery pending, type another sentence, then resume delivery. Verify one outgoing message and exactly the new draft. Repeat after reconnect. Never delay the local handoff just to simulate network latency.''')
data['test_local_queue.py']=('''import unittest
from package import route
class Early(unittest.TestCase):
 def test_submit(self):
  for q in '''+repr([Path(f'../research-{n}/brief.txt').read_text() for n in [206,212]])+''':
   h=route.guidance(q,True)
   self.assertIn('Queue before await. Focus before await.',h)
   self.assertIn('Ignore blur saves from retired inputs.',h)
   self.assertLessEqual(len(h),1450)
   self.assertNotIn('Queue before await.',route.guidance(q.replace('localStorage','a server'),True))
''').encode()
dest='UX-Instinct-v2.17.48-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
