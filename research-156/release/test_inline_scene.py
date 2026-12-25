import unittest
from package import route
class Scene(unittest.TestCase):
 def test_mouse_and_keyboard(self):
  q="Build a 3D room planner. Drag furniture across the floor."
  h=route.guidance(q,True)
  for phrase in ["grabbing pointer","Ctrl/Cmd+Z","Shift+Ctrl/Cmd+Z","outside text inputs","phone, split pane and desktop","keep redo","camera separate"]:
   self.assertIn(phrase,h)
  self.assertIn("checks ",route.guidance(q))
  self.assertNotIn("checks ",h)
 def test_other_topics(self):
  self.assertNotIn("grabbing pointer",route.guidance("Create a chat app with messages queued until the connection returns.",True))
