import unittest
from package import route
class LayoutRecovery(unittest.TestCase):
 def test_scope(self):
  q='Build a 3D stage planner. Drag furniture across the floor. Include a list of props. Standalone HTML.'
  h=route.guidance(q,True)
  self.assertIn('never mid-drag',h)
  self.assertLessEqual(len(h),1450)
  for s in ('No persistence','No browser storage','Use localStorage','Private kiosk','Avoid saving','Do not persist changes','Session only','Reset on reload','Start fresh on every load','Stateless','In memory only','Cloud backend'):
   self.assertNotIn('never mid-drag',route.guidance(q+' '+s,True),s)
 def test_preserve_tree(self):
  q='Build a 3D room editor with draggable models. Add a scene tree for selecting models.'
  h=route.guidance(q,True)
  for term in ['selectiontree','manipulation','tree navigation','Arrow keys nudge']:self.assertIn(term,h)
