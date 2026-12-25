import unittest
from package import route
class Gallery(unittest.TestCase):
 def test_venue(self):
  q="Create Plinth, a 3D exhibition planner for an art gallery. A curator is arranging a red bench, a blue sculpture and a yellow kiosk in a 12 by 9 metre hall. They can drag each piece across the floor, orbit the camera and inspect the installation from the front, right, back or left. Include an editable exhibition title and an inventory showing each piece's live X and Z position in metres. Render the hall in one canvas. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n"
  h=route.guidance(q,True)
  self.assertIn("Never start a move on repeat",h)
  self.assertIn("overlapping text",h)
  self.assertLessEqual(len(h),1450)
  self.assertIn("gallery",route.plan(q+" Include a photo gallery with thumbnails.")[0])
  for t in ["read-only inventory","static inventory","noninteractive inventory","stock inventory of prices for items","inventory of materials"]:
   self.assertFalse(route.object_rows(q.replace("inventory",t)),t)
  self.assertFalse(route.object_rows(q+" Mouse only."))
