import unittest
from package import route
class Acceptance(unittest.TestCase):
 def test_handoff(self):
  for q in ['Create Selvage, the workspace of a small textile print studio. Its current projects are Dune, Sea Glass and Firefly. For each project the designer can revise the design brief and chat with the print technician. Include original repeating pattern artwork, ink swatches, fabric, print dimensions, sample dates and a production schedule. Add an offline switch. Populate everything with believable material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n', "Build Side B, a record label's workspace for preparing three vinyl releases called Sundial, Night Ferry and Static Bloom. For each release the producer can edit the liner notes and chat with the mastering engineer. Include original cover artwork, a track list grouped by side with durations, pressing details, credits and a release calendar. Add an offline switch. Populate everything with believable material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n", 'Build Playbill Lane, the production desk of a small puppet theatre. Its upcoming shows are Lanterns, Paper Moon and The Whale. For each show, the producer can revise the synopsis and chat with the stage manager. Include a cast sheet, performance dates, running time, a list of props and original poster art for each show. Add an offline switch. Populate everything with believable material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n']:
   h=route.guidance(q,True)
   self.assertIn('Clear on enqueue. Keep any iframe',h)
   self.assertIn('Queue before await.',h)
   self.assertIn('Ignore blur saves',h)
   self.assertLessEqual(len(h),1450)
   self.assertNotIn('Clear on enqueue',route.guidance(q.replace('localStorage','a server'),True))
 def test_edit(self):
  q="Build Orbit Hall, a 3D layout planner for a science museum's new exhibition gallery. The curator has a red rover, a blue capsule and a yellow lander in a 14 by 10 metre room. Let them drag exhibits across the floor, orbit the camera, and view the room from the front, right, back and left. Provide an editable exhibition name and an inventory showing live X and Z coordinates for each object in metres. Render the room in one canvas. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n"
  self.assertIn('row or canvas click',route.guidance(q,True))
  self.assertNotIn('row or canvas click',route.guidance(q+' Mouse only.',True))
