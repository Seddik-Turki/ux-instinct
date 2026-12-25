from pathlib import Path
base=Path('../research-342')
s=(base/'rotation.py.txt').read_text()
s=s.replace(" verb=r'",r""" text=re.sub(r'\b(?:drag (?:the |a |an )?(?:[\w-]+ )?(?:[\w-]+) to (?:set|adjust|change) its angle|(?:adjust|set|change) the angle of (?:the |each |a |an )?(?:hinged |swivelling )?(?:panels?|leaves|slats?|doors?|arms?|blades?|joints?)|drag (?:the )?(?:free )?end of (?:each |a |the )?(?:arm|leaf|blade|panel) to rotate it)\b',lambda m:m[0] if has(r'camera|map|model|view|picture|photo|picture|image|light|slider|label|handle|sphere|globe',m[0]) else 'rotate the part',text)
 verb=r'""")
s=s.replace("drag (?:the |a |an )?(?:[\\w-]+ )?(?:[\\w-]+) to","drag (?:the |a |an )?(?:[\\w-]+ )?(?:vane|slat|blade|panel|arm|part|door|leaf|wing) to").replace('picture|photo|picture|','picture|photo|')
s=s.replace('turn|swivel|spin','turn|swing|swivel|spin').replace('my|our) ){0,3}', 'my|our|left|right|upper|lower|blue|green|red|two|three|four|both|hinged) ){0,4}').replace('(?:to (?:orbit|pan|inspect)','(?:off|on and off|on or off|on$|to (?:orbit|pan|inspect)')
s=s.replace("  if re.fullmatch(noun,item)","  if m[0].startswith('turn ') and re.match(r' on(?:[.,;!?]|$)',after):continue\n  if re.fullmatch(noun,item)")
Path('rotation.py.txt').write_text(s)
s=(base/'rotation.tests').read_text()+""" def test_variants(self):
  for ok in ['change the angle of each hinged panel','turn the upper vane about its axle','drag the free end of the arm to rotate it','rotate both blades']:
   self.assertIn('signed angle',route.guidance('Build a 3D editor. Users '+ok+' and chat with a designer.',True))
  for no in ['turn panels on and off','turn the handles off','drag a camera to adjust its angle','turn off the panel','change the angle of the camera']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D viewer. Users '+no+'.',True))
"""
Path('rotation.tests').write_text(s)
s=(base/'build.py').read_text().replace('342','344').replace('340','342').replace('339','340').replace('2.17.84','2.17.85').replace('2.17.83','2.17.84').replace('7a29417136df814efb90de663e94afd69563c1691eea9fc116b97ead1d2da435','025a757a31a00ebfa3ff1eecfe30f9fce61b6ddcdbf85b44c434137a674cb975')
s=s[:s.index(" a='def _guidance")]+""" import re
 a=Path('../research-342/rotation.py.txt').read_text()
 assert s.count(a)==1
 s=s.replace(a,Path('rotation.py.txt').read_text())
"""+s[s.index(' data[k]=s.encode()'):]
Path('build.py').write_text(s)

