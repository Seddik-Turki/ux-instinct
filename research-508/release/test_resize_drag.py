from package import route
import unittest
class DragResize(unittest.TestCase):
 def test_active_drag(self):
  for suffix in ['',' Use only temporary memory.',' No storage.']:
   h=route.guidance('Build a standalone HTML 3D room planner with draggable tables, a sofa and object inventory. Users can drag furniture on a floor and orbit the camera.'+suffix,True)
   self.assertLessEqual(len(h),1450)
   for cue in ['On canvas shift/resize','last pointer','before move/up','release with no motion','2px','keep redo','grabbing pointer','Reuse existing UI']:
    self.assertIn(cue,h)
 def test_unrelated(self):
  for q in ['Build a chat room for architects.','Create a gallery of product photos.','Build a sortable queue.','Build a read-only 3D model viewer with orbit and zoom.']:
   self.assertNotIn('On canvas shift/resize',route.guidance(q,True))
