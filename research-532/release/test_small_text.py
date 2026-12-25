import unittest
from package import route
class SmallText(unittest.TestCase):
 def test_secondary(self):
  for q in ['Build a team chat with shared drafts across tabs.', 'Build a 3D product configurator. Orbit a divider, drag each outer panel independently about its vertical hinge and set its angle in degrees.']:
   s=route.hook(q,True)['hookSpecificOutput']['additionalContext']
   self.assertEqual(s.count('4.5:1'),1)
   self.assertLessEqual(len(s),1450)
   self.assertNotIn('4.5:1',route.guidance(q,False))
 def test_exclusions(self):
  for q in ['Write documentation about a messaging app.', 'Make a poster.', 'Create a read-only 3D viewer. Orbit the model.', 'Build a cart with bulk actions.', 'Make a photo carousel.', 'Implement only the chat backend.']:
   self.assertNotIn('4.5:1',route.guidance(q,True) or '')
 def test_mixed(self):
  q='Build a 3D folding box app. Orbit and drag each wing independently about its vertical hinge and set its angle in degrees. Include an editable scene description, editable rigging notes, saved editions of both texts that can be restored, and team chat. Use localStorage. Return one self-contained standalone HTML file in a single fenced HTML block. No external resources or network calls. This is a code-only reply. Do not use tools or run commands.'
  s=route.guidance(q,True)
  for t in ['4.5:1','immediate Ctrl+Shift+Z','Keep remote edits or stop','Fit model + slider','Keep later edits','BOTH texts','Arrow keys nudge.']:
   self.assertIn(t,s)
  self.assertLessEqual(len(s),1450)
