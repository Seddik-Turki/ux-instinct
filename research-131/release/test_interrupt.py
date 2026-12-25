import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Interrupt(unittest.TestCase):
 def test_direct_and_passive(self):
  for q in ['Build a WebGL planner with draggable chairs.', 'Create a 3D room where desks can be moved.','Build a 3D stage where a designer slides props.']:
   ids,body=route.select(q)
   self.assertIn('manipulation',ids)
   for s in (body,route.deferred(q)):
    for term in ('redo','blur','lost capture','pose'):self.assertIn(term,s)
 def test_exclusions(self):
  for q in ['Create a WebGL room without draggable chairs.', 'Build a 3D preview where desks cannot be moved.', 'Make a list of draggable items.']:
   self.assertNotIn('manipulation',route.select(q)[0])
