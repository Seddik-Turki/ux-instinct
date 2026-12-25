import unittest
from package import route
from itertools import combinations
class SharedEditing(unittest.TestCase):
 base='Build a 3D workbench. Drag a vane around its shaft. Set the angle in degrees. '
 def test_scopes(self):
  for q in ['Use localStorage.', 'Use IndexedDB.', 'Share across tabs.']:
   for writing in ['', 'Edit the label and script. Save and restore earlier versions of the writing. ']:
    extras=['Offline outbox and queued messages.', 'Threaded replies.', 'File attachments.']
    for j in range(4):
     for parts in combinations(range(3),j):
      h=route.guidance(self.base+writing+'Include team chat. '+q+' '+' '.join(extras[k] for k in parts),True)
      self.assertLessEqual(len(h),1450)
      for t in ['part key','Arrow keys','4px/degree','Send once','Avoid direct frame reads']+[['durable','reply IDs','file picker'][k] for k in parts]:
       self.assertIn(t,h)
      if writing:self.assertIn('replay restore then typing',h)
 def test_exclusions(self):
  for q in ['','Do not use localStorage.', 'Single-tab only. Use localStorage.', 'Use localStorage but never sync across tabs.', 'Use browser storage for session-only data.']:
   self.assertNotIn('part key',route.guidance(self.base+q,True))
  self.assertNotIn('part key',route.guidance('Build a static 3D viewer with localStorage.',True) or '')
