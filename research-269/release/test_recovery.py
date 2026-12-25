import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Recovery(unittest.TestCase):
 def test_editor(self):
  task='Finish Margin, an article editor with a proposed change and previous versions. Let writers edit the article, decide on the proposed replacement in paragraph two and access saved versions in this browser. Read-only project. Return HTML inline.'
  self.assertTrue({'reviewedits','versions','editor'}<=set(route.select(task)[0]))
  for brief in [task,'Build a manuscript editor with proposed changes and version history.']:
   hint=route.deferred(brief)
   self.assertIn('Undo',hint)
   self.assertIn('draft',hint)
   self.assertLess(len(hint),600)
 def test_scope(self):
  for brief in ['Edit the article about an editor and its previous versions.', 'Edit the article for a new manuscript editor with proposed changes.', 'Write an article about a browser editor.', 'Build a read-only article archive.']:
   self.assertFalse(set(route.select(brief)[0])&{'reviewedits','versions','reentry'})
  self.assertNotIn('versions',route.select('Make an article editor that omits all previous versions.')[0])
  self.assertNotIn('outbox',route.select('Make a chat that reports when the network returns but never queues messages.')[0])
  self.assertIn('outbox',route.select('Create a messaging app where replies wait until the train has service again.')[0])

