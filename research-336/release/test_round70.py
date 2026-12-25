import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Transfer70(unittest.TestCase):
 def test_actions(self):
  for q,yes,no in [
   ('Build a direct message inbox where replies wait for a phone to regain signal.','chat outbox',''),
   ('Create a notebook for composing entries.','reentry editor',''),
   ('Make a shared article editor with proposed changes and previous versions.','versions reviewedits',''),
   ('Build an article editor without previous versions.','editor','versions'),
   ('Build a 3D studio for sliding cabinets along a wall.','media manipulation',''),
   ('Make a chat where messages wait for moderator approval.','chat','outbox'),
   ('Build a 3D catalog that does not let shoppers move furniture.','media','manipulation')]:
   with self.subTest(q=q):
    ids,body=route.select(q)
    self.assertTrue(set(yes.split())<=set(ids))
    self.assertFalse(set(no.split())&set(ids))
    self.assertLessEqual(len(body),1450)
