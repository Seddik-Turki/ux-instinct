from package import route
import unittest
class Target(unittest.TestCase):
 def test_target(self):
  h=route.guidance('Build a 3D stage editor. Drag props on a floor and orbit the camera. Include a scenery inventory showing live X and Z coordinates.',True)
  for phrase in ['Only focused item','Ignore camera buttons','Test render and picking']:
   self.assertIn(phrase,h)
 def test_viewer(self):
  self.assertNotIn('Only focused item',route.guidance('Build a read-only orbit viewer for a single 3D model.',True))

 def test_short_landscape(self):
  q='Build a 3D room planner. Drag the props around the floor and show the object list.'
  h=route.guidance(q,True)
  for phrase in ['picking at 568x320','Arrow keys nudge','overlapping text','Move hit areas too']:
   self.assertIn(phrase,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('568x320',route.guidance('Build a 3D viewer. Drag to orbit the camera.',True))

 def test_inventory_units(self):
  lead='Build a 3D room planner. Drag props across the floor. '
  for field in ['prop positions in metres', 'coordinates (ft) of all props', 'equipment coordinates in cm']:
   cue=route.guidance(lead+'Show '+field+' in the inventory.',True)
   self.assertIn('Arrow keys nudge',cue)
   self.assertIn('568x320',cue)
   self.assertLessEqual(len(cue),1450)
  for field in ['camera coordinates in metres', 'shelf locations in cm', 'supplier locations (m)']:
   self.assertNotIn('Arrow keys nudge',route.guidance(lead+'List '+field+' in the equipment inventory.',True))
