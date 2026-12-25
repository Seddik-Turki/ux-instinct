import unittest
from package import route
class Sibling(unittest.TestCase):
 def test_workspace_save(self):
  q='Build a project workspace to edit a lighting brief and chat with the gaffer. Include an offline switch and use localStorage as the simulated backend. Return standalone HTML. '
  for options in ['', 'Edit quantities. ','Edit quantities. Allow manual reordering of cues using drag handles. ','Show an outbox with delivery status. ']:
   for language in ['','Support Arabic and English.']:
    with self.subTest(options=options,language=language):
     h=route.guidance(q+options+language,True)
     self.assertLessEqual(len(h),1450)
     for key in ['Design first','Keep chat draft and Redo','Save only changed fields','Clear on enqueue','short heights','IME','focused field']:
      self.assertIn(key,h)
     self.assertEqual('dir=auto' in h,bool(language))
 def test_boundaries(self):
  for q in ['Build a standalone HTML chat UI with localStorage.','Build an offline lighting brief editor with localStorage.','Create a 3D layout planner with object controls.','Build a read-only chat log viewer.']:
   self.assertNotIn('Save prose unchanged',route.guidance(q,True))
