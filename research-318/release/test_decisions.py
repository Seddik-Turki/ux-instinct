import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Decisions(unittest.TestCase):
 def test_whole_action(self):
  for q,checks in [
   ('Make a manuscript editor with inline suggestions',['proposal status','duplicate text']),
   ('Create an application form with drafts that users can save and resume',['reopen it','other records','clear of Save']),
   ('Build a document editor with version history',['reopening']),
   ('Add a toast after an upload',['block clicks']),
   ('Build an assembly viewer with a navigation cube',['asymmetric landmark'])]:
   with self.subTest(prompt=q):
    ids,body=route.select(q)
    for part in checks:self.assertIn(part,body)
    self.assertLessEqual(len(body),1450)
    self.assertLessEqual(len(ids),4)
