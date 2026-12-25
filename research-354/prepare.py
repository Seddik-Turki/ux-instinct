from pathlib import Path
base=Path('../research-349')
def get(k):return (base/k).read_text(encoding='utf8')
def put(k,s):Path(k).write_text(s,encoding='utf8')
src=get('build.py').replace('research-346','research-349').replace('126cdf568589d839fb3ee0ea2fd97689dec294183206e4fe4008c8397df66cac','2fe46c6282086c3dbdf2630d89cc88832b08bf45d97b8782d7711287bf9ae46d').replace('2.17.87','2.17.88').replace('2.17.86','2.17.87').replace("replace('346','349').replace('344','346')","replace('349','354').replace('346','349')")
put('build.py',src)
s=get('rotation.py.txt')
s=s.replace(' verb=r',Path('patterns.txt').read_text()+' verb=r',1).replace('parts?|meshes','parts?|vanes?|meshes').replace('each|selected|individual','each|either|selected|individual')
s=s.replace('Prefix SVG IDs separately from control IDs.','Prefix SVG IDs. Bind Send clicks directly in sandboxed forms.').replace('Keep competing drafts on reopen.', 'Keep competing drafts.').replace('Test Enter and Send separately for single-line chat.', 'Test Enter and Send separately in single-line chat.')
put('rotation.py.txt',s)
put('rotation.tests',get('rotation.tests')+"""
 def test_alternative_phrasing(self):
  for phrase in ['tilt each slat around its axle','drag doors on their hinges','turn either panel about its hinge','set each wing angle by dragging it']:
   h=route.guidance('Build a 3D editor. Users '+phrase+' and chat with our designer.',True)
   for term in ['signed angle','Bind Send clicks directly','SVG IDs']:
    self.assertIn(term,h)
  for phrase in ['rotate automatically','do not drag the arm around its hinge','drag the camera around the door','turn either panel off','show blades rotating automatically around the spindle']:
   self.assertFalse(route.angular_edit(phrase))
""")

