import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Language(unittest.TestCase):
 def test_phrasing(self):
  for q,k in [('Create an editor with suggestion mode','reviewedits'),('Build an intake form for people who finish later','reentry'),('Let people pick selectable parts in a 3D assembly','picking'),('In our team chat a post is duplicated','outbox')]:
   self.assertIn(k,route.select(q)[0])
 def test_exclusions(self):
  for q,k in [('Show failed messages in a dead letter queue','outbox'),('Build a reactive form without a save for later action','reentry'),('Add selectable parts to inventory','picking')]:
   self.assertNotIn(k,route.select(q)[0])
