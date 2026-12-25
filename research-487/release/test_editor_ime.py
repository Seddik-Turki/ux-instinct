import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class EditorIME(unittest.TestCase):
 def test_preedit(self):
  for q in ['Build a document editor.', 'Build an article editor with proposed edits and previous versions.', 'Build a manuscript editor with suggested changes.']:
   ids,body=route.select(q)
   self.assertEqual(body.count('IME preedit'),1)
   self.assertIn('Cancel keeps redo',body)
   self.assertIn('IME preedit',route.deferred(q))
   if 'editor' in ids:
    for term in ['native undo','Ctrl/Cmd+S','selection','focus']:self.assertIn(term,body)
 def test_scope(self):
  for q in ['Create a 3D scene editor.', 'Build a table with editable rows.', 'Build a signup form with draft recovery.']:
   self.assertNotIn('IME preedit',route.deferred(q))
