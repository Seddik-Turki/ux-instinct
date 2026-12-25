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

class Transfer(unittest.TestCase):
 def test_domain_pairs(self):
  for q,want,avoid in [('Build a translator directory with translator suggestions', [], ['reviewedits']), ('Build a 3D viewer with a parts tree but no picking', [], ['picking']), ('Show a report for saved applications in a registration dashboard', [], ['reentry']), ('Add accept and reject controls to proposed corrections in a document', ['reviewedits'], []), ('Build a CAD browser with linked parts tree', ['selectiontree', 'picking'], []), ('Create a translation editor without reviewer suggestions', [], ['suggestions', 'reviewedits']), ('Build a 3D viewer with a parts tree without an assembly tree', ['selectiontree', 'picking'], []), ('Make a translator directory with search suggestions', ['suggestions'], ['reviewedits']), ('Create an editable translation pane with reviewer suggestions and accept and reject buttons', ['reviewedits'], ['suggestions']), ("Build a translator's desk with reviewer suggestions, autosave, and a change log", ['reviewedits'], ['suggestions']), ('Build a bilingual editor with translator suggestions and a search autocomplete', ['reviewedits', 'suggestions'], []), ('Create a writing desk with copyeditor suggestions and rejection reasons', ['reviewedits'], ['suggestions']), ('Build an editable film review page with search suggestions', ['suggestions'], ['reviewedits']), ('Build a product review form with suggested products', [], ['reviewedits']), ('Create a dashboard for finding freelance translators using search suggestions', ['suggestions'], ['reviewedits']), ('Create a translation editor without reviewer suggestions', [], ['reviewedits']), ('Build an expense claim form with saved applications and submission', ['reentry'], []), ('Make a sign-up form listing saved applications', ['reentry'], []), ('Show saved applications in a desktop launcher', [], ['reentry']), ('Create a contact form with no saved applications', [], ['reentry']), ('Create a report of saved applications by month', [], ['reentry']), ('Make a CAD model viewer with a parts tree and visibility toggles', ['selectiontree', 'picking'], []), ('Build a 3D exploded diagram with a parts hierarchy', ['selectiontree', 'picking'], []), ('Build a parts tree for an automotive webshop', [], ['selectiontree', 'picking']), ('Build a 3D model viewer without a parts tree', [], ['selectiontree']), ('Build a product viewer with 3D imagery and component pricing', [], ['selectiontree'])]:
   with self.subTest(q=q):
    ids=route.select(q)[0]
    self.assertTrue(set(want)<=set(ids),ids)
    self.assertFalse(set(avoid).intersection(ids),ids)
