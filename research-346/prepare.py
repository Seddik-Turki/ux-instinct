from pathlib import Path
base=Path('../research-344')
s=(base/'rotation.py.txt').read_text()
s=s.replace('Check narrow layouts.', 'Check narrow layouts. If using WebGL, match shared uniform precision across shaders. Verify first draw and picking.').replace('Preserve later edits.', 'Preserve later edits. Check unique IDs. For single-line chat test Enter and Send separately. Respect multiline and IME.')
Path('rotation.py.txt').write_text(s)
s=(base/'rotation.tests').read_text()+""" def test_renderer_and_send(self):
  q='Build a 3D editor. Rotate the doors on their hinges and edit notes.'
  a=route.angular_checks({'manipulation'},[])
  self.assertIn('uniform precision',a)
  self.assertNotIn('single-line chat',a)
  for flags in [[],['--files','--thread']]:
   b=route.angular_checks({'manipulation','chat','outbox'},flags)
   self.assertLessEqual(len(b),route.LIMIT)
   self.assertIn('Enter and Send separately',b)
   self.assertIn('multiline and IME',b)
"""
Path('rotation.tests').write_text(s)
s=(base/'build.py').read_text().replace('344','346').replace('342','344').replace('340','342').replace('2.17.85','2.17.86').replace('2.17.84','2.17.85').replace('025a757a31a00ebfa3ff1eecfe30f9fce61b6ddcdbf85b44c434137a674cb975','197ece78c9353efbc134fc12ee401705c56738ffd7c42020121122f959405b75')
s=s.replace("['generate.py','build.py']","['generate.py','build.py','revise.py','prepare.py']")
Path('build.py').write_text(s)
