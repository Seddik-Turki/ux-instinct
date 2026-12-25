from pathlib import Path
base=Path('../research-354')
def get(k):return (base/k).read_text(encoding='utf8')
def put(k,s):Path(k).write_text(s,encoding='utf8')
src=get('build.py').replace('research-349','research-354').replace('2fe46c6282086c3dbdf2630d89cc88832b08bf45d97b8782d7711287bf9ae46d','ffcaa52f2831e8be131a19fe2180aa016d18d485099b280d7683295658f00ec9').replace('2.17.88','2.17.89').replace('2.17.87','2.17.88').replace("replace('349','354').replace('346','349')","replace('354','357').replace('349','354')")
put('build.py',src)
s=get('rotation.py.txt')
s=s.replace('louv(?:er|re)s?', 'louv(?:er|re)s?').replace(' explicit=[',r""" mount=r'(?:(?:an?|the|its|their|each) )?(?:(?:own|long|longitudinal|central|shared|short|fixed|horizontal|vertical|local|side|individual|main|common|offset|parallel) ){0,3}'+pin
 explicit=[""")
s=s.replace("(?:around|about|on) (?:an?|the|its|their) '+pin","(?:around|about|on) '+mount")
s=s.replace("r'tilt '+which", "r'(?:tilt|tilting|swivel|pivot|rotate) '+which")
s=s.replace("r' (?:off|on and off", "r' (?:automatically|as an animation|on a loop|on a schedule|off|on and off")
s=s.replace('Verify first draw and picking.','Draw after sizing. Check picking.').replace('Test top and oblique arcs.', 'Test axial and oblique arcs.')
put('rotation.py.txt',s)
put('rotation.tests',get('rotation.tests')+"""
 def test_axle_modifiers(self):
  for phrase in ['tilt each slat around its own long axle','tilt the louvers about their horizontal axes','drag the arm around a central pin','pivot each shutter on its side hinge','tilting each vane about its longitudinal axis']:
   h=route.guidance('Build a 3D editor. Allow '+phrase+' and chat with a designer.',True)
   self.assertIn('signed angle',h)
   self.assertIn('Bind Send clicks',h)
  for phrase in ['tilt the camera around its own long axle','tilt the slats automatically','tilt the slats around their axes automatically','do not tilt the louvers around their hinges','tilt the viewport around a central axis','rotate a map around a local axis','pan the view over a hinged door']:
   self.assertFalse(route.angular_edit(phrase),phrase)
""")

