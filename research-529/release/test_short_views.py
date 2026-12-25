import unittest
from package import route
class ShortViews(unittest.TestCase):
 def test_scene(self):
  q='Build a 3D product configurator. Orbit a divider, drag each outer panel independently about its vertical hinge and set its angle in degrees.'
  s=route.guidance(q,True)
  self.assertIn('Reserve control space',s)
  self.assertIn('Arrow keys nudge.',s)
  self.assertLessEqual(len(s),1450)
 def test_hinge_phrasing(self):
  for part in ['each outer panel independently','the inner door','both wings independently','each left panel']:
   text='Build a 3D product viewer. Drag '+part+' about its vertical hinge.'
   self.assertTrue(route.angular_edit(text.lower()),text)
  for prefix in ['Do not ', 'Never ', 'Show footage of a customer who can ', 'Do not allow customers to ']:
   text='Build a 3D camera viewer. '+prefix+'drag each outer panel independently about its vertical hinge.'
   self.assertFalse(route.angular_edit(text.lower()),text)
 def test_rooms(self):
  s=route.guidance('Build a team chat with shared drafts across tabs.',True)
  self.assertIn('jump button clear',s)
  self.assertIn('Never revive A.',s)
  self.assertLessEqual(len(s),1450)
 def test_skip(self):
  for q in ['Build a static poster.', 'Create a 3D read-only viewer. Orbit the model.', 'Document a messaging app with rooms.', 'Implement only the chat backend.', 'Make a carousel of product photos.']:
   s=route.guidance(q,True) or ''
   self.assertNotIn('jump button clear',s)
   self.assertNotIn('Reserve control space',s)
