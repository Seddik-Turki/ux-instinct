import unittest
from package import route
class SceneExclusions(unittest.TestCase):
 def test_exclude(self):
  q='Build a 3D scene editor. Drag props across the floor. '
  for phrase in ['No chat or messaging.','Omit the chat feature.', 'Show a chat icon linking to an external help page.', 'Without integrated chat.', 'Exclude the team chat panel.']:
   h=route.guidance(q+phrase,True)
   self.assertNotIn('remote Send',h)
   self.assertIn('grabbing pointer',h)
  for phrase in ['Include chat. No chat notifications.', 'Omit the chat panel, but add a group chat in its own window.']:
   self.assertIn('remote Send',route.guidance(q+phrase,True))
 def test_slide(self):
  q='Build a 3D kitchen editor. Users slide objects along the floor and chat with the designer.'
  self.assertIn('remote Send',route.guidance(q,True))
