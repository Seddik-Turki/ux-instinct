import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class IndirectCases(unittest.TestCase):
 def test_action_in_context(self):
  for q,key in [('Build an application form users can save for later','reentry'),('Build a messenger for trains with no signal','outbox'),('Let editors mark up a chapter','reviewedits'),('Create a CAD viewport with a component tree','picking')]:
   self.assertIn(key,route.select(q)[0])
 def test_avoid_unrelated_work(self):
  for q,key in [('Build a resume builder','reentry'),('Create a product picker for a shopping cart','picking'),('Build a product page with suggested products','reviewedits'),('Make a form to edit the message above the button','correction')]:
   self.assertNotIn(key,route.select(q)[0])
