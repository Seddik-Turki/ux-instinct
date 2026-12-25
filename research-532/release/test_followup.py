from package import route
import unittest
class Followup(unittest.TestCase):
 def test_specific(self):
  for topic,term in [('chat','same revision'),('editor','reopen twice'),('edits','reopen twice'),('manipulation','1 px'),('media','full boxes')]:
   ids,s=route.render([topic],True)
   self.assertIn(term,s)
   self.assertLessEqual(len(s),1450)
   self.assertEqual(ids,[topic])
  self.assertNotIn('full boxes',route.render(['media'],False)[1])
  self.assertNotIn('reopen twice',route.render(['navigation'])[1])
  for keys in [['chat','editor','media'],['manipulation','media','chat'],['tabs','edits','navigation']]:
   self.assertLessEqual(len(route.render(keys,True)[1]),1450)

 def test_compact(self):
  for keys in [['media','manipulation'],['media','manipulation','chat']]:
   self.assertIn('Move 1 px',route.render(keys,True)[1])
  self.assertIn('same revision',route.render(['chat','edits'])[1])
