import unittest
from package import route
from test_wheel import brief
class Scroll(unittest.TestCase):
 def test_scene(self):
  for suffix in ['',' Fixed scale.',' Keep page scrolling.']:
   s=route.guidance(brief+suffix,True)
   self.assertIn('scroll/resize',s)
   self.assertIn('Escape',s)
   self.assertLessEqual(len(s),1450)
 def test_scope(self):
  for keys in [['media','manipulation'],['manipulation']]:
   s=route.render(keys,True)[1]
   self.assertIn('scroll',s.lower())
   self.assertIn('1 px',s)
  self.assertNotIn('scroll/resize',route.guidance('Build a team chat app.',True))
