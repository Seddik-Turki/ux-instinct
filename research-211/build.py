from pathlib import Path
exec(Path('../research-208/build.py').read_text().split('original=')[0].replace('research-205','research-208').replace('753f2cd2108a4e56dc4950d5ae69772999ab39560b69a4b0b999ce88871b4224','738aaccd32b951884683e89b526b8982e3ae4a986d093b0e61c80be80c8bb818'))
for n in ['README.md','INSTALL.md']:change(n,'2.17.45 candidate','2.17.46 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 old=" return stage+'Then, before finishing, apply this when relevant. '+cue+'Keep the focal point, hierarchy and usable alternatives intact.'"
 change(n,old,old.replace(' return stage',' body=stage')+"""
 extra='Ignore blur saves from retired inputs. '
 anchor='Focus before await.'
 if anchor in cue and len(body)+len(extra)<=LIMIT:
  body=body.replace(anchor,extra+anchor,1)
 return body""")
change('ux-instinct/references/continuity.md','## Conversations','''## Conversations

If sending replaces the composer, mark the old input inactive before detaching it. Ignore its late blur saves. Keep normal draft saves on ordinary focus changes. Send, then type immediately. Check that the next draft starts empty, accepts only the new text and stays separate after Undo, reconnect and reopen. Preserve the original on failed sends.''')
data['test_retired.py']=('''import unittest
from package import route
class Retired(unittest.TestCase):
 def test_late_blur(self):
  q='''+repr(Path('../research-206/brief.txt').read_text())+'''
  h=route.guidance(q,True)
  self.assertIn('Ignore blur saves from retired inputs.',h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('retired inputs',route.guidance('Make a 3D sofa configurator.',True))
''').encode()
dest='UX-Instinct-v2.17.46-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
