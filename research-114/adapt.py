from study import *
prev=root.parent/'research-113'
for name in 'common.py camera.py probe.py navigation.py tabtest.py canvas_keys.py release.py capture.py layout.py measure.js ink.js bounds.js measure_build.py scout.py summary.py live.py ballot_test.py compare.py qa.py integration.py coverage.py cluster.py'.split():
 s=get(prev/name)
 if name=='coverage.py':s=s.replace('[112,113]','[113,114]')
 elif name in ['live.py','ballot_test.py','compare.py','qa.py']:
  s=s.replace('113','114').replace('Soundcheck','Bayline').replace('Drum kit','Kiln').replace('drum kit','kiln').replace('show name','layout name').replace('instrument','item').replace('each stage','each layout')
 elif name=='probe.py':
  s=s.replace("['keyboard','drum(?:s| kit)?','(?:upright )?bass']","['workbench','kiln','shel(?:ving(?: unit)?|ves|f)']").replace('keyboard|drums?|bass','workbench|kiln|shelving').replace('edit show|rename','edit|rename').replace('t=p.locator(\\','t=p.locator(\\')
 elif name in ['navigation.py','tabtest.py']:s=s.replace('drum(?:s| kit)?','kiln').replace("'drum'","'kiln'")
 Path(name).write_text(s,encoding='utf8')
s=get(prev/'bundle.py').replace('2.17.15','2.17.16').replace('2.17.14','2.17.15')
s=s[:s.index('.replace(b\'## Keyboard')]+""".replace(b'## Scene typography',b'''## Named layouts

An editable title on a 3D planner should keep keyboard placement available. While typing the title, arrow keys and text undo belong to the text field.

## Scene typography''')
h=get(root/'revised.txt').strip()
data['test_named_layout.py']=('''import unittest
from package import route
class NamedLayout(unittest.TestCase):
 def test_named(self):
  q='''+repr(prompt('stage1'))+'''
  self.assertEqual(route.guidance(q,True),'''+repr(h)+''')
  self.assertNotIn('Arrow keys',route.guidance(q+' Mouse only.',True))
  self.assertNotIn('Arrow keys',route.guidance('Edit the layout name in a settings panel.',True))
''').encode()
"""+s[s.index("dest='UX"):]
Path('bundle.py').write_text(s)

