import unittest,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'package'))
import route
class Guide(unittest.TestCase):
 def test_selected_actions(self):
  guide=(root/'PROJECT-GUIDE.md').read_text(encoding='utf8')
  ids=[line.split(' = ')[0] for line in guide.splitlines() if ' = ' in line]
  self.assertEqual(len(set(ids)),22)
  for key in ids:self.assertIn(key,route.render([key])[0])
  self.assertNotIn('UXCHECKS',guide)
  for key in ['ux-instinct/SKILL.md','PROJECT-GUIDE.md']:
   self.assertIn('Keep focus still on page load',(root/key).read_text(encoding='utf8'))
  ids,body=route.render(['reentry','edits','submit'])
  self.assertIn('reentry',ids)
  self.assertIn('field and range',body)
  self.assertLessEqual(len(body),1450)
