import unittest
from package import route
class RestoreTyping(unittest.TestCase):
 def test_history(self):
  q='Build a 3D packaging editor. Drag the lid around its hinge. Edit a label and instructions. The studio saves and restores earlier versions of the writing. Add team chat and a message outbox. Return standalone HTML.'
  s=route.guidance(q,True)
  for t in ['replay restore then typing','Keep focus','Retire sent history','Arrow keys']:self.assertIn(t,s)
