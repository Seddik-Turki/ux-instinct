from package import route
import unittest
class Publication(unittest.TestCase):
 def test_copy(self):
  for verb in ['edit the jacket copy','rewrite the book blurb','revise the back-cover text','edit the synopsis']:
   q='Build a print desk. Staff can '+verb+' and exchange messages with the artist. Include an offline switch. Use localStorage. Return standalone HTML.'
   self.assertIn('Fresh tab opens choice.',route.guidance(q,True))
   for bad in ['edit the jacket copy font','edit the cover image','never edit the blurb','edit the release date']:
    self.assertNotIn('Fresh tab opens choice.',route.guidance(q.replace(verb,bad),True))

 def test_chosen_revision(self):
  q="Build Folio, a workspace for a small publishing house. Three books are heading to print this month, The Blue Gate, Winter Roses and Narrow Seas. The editor can revise each book's back cover copy and exchange messages with its illustrator. Include original illustrated covers, a print calendar, edition details, production milestones and an offline switch. Use localStorage as the simulated backend and invent the sample data. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project."
  for suffix in ['', ' Include a print volume chart.']:
   h=route.guidance(q+suffix,True)
   self.assertIn('Persist chosen ID even unchanged.',h)
   self.assertIn('Fresh tab opens choice.',h)
   self.assertLessEqual(len(h),1450)
   if suffix:self.assertIn('chart axes',h)
  for suffix in [' No storage.', ' Single tab only.',' No drafts.']:
   self.assertNotIn('Persist chosen ID',route.guidance(q+suffix,True))

 def test_conflict_send(self):
  q='Build a studio desk with collections. Edit the product description and chat with the potter per collection. Include prices and an offline switch. Use localStorage as a simulated backend. Return standalone HTML.'
  h=route.guidance(q,True)
  for part in ['Never autofill alternatives on Send.', 'Persist chosen ID even unchanged.', 'Focus before await.']:
   self.assertIn(part,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('autofill alternatives',route.guidance('Edit a local document. No messaging.',True))

 def test_clean_peer(self):
  q='Build a studio desk with collections. Edit the product description and chat with the potter per collection. Include prices and an offline switch. Use localStorage as a simulated backend. Return standalone HTML.'
  h=route.guidance(q,True)
  for part in ['Sync clean focused fields across tabs.', 'Never autofill alternatives on Send.', 'Persist chosen ID even unchanged.','IME cancel adopts newer tab drafts.']:
   self.assertIn(part,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('Sync clean fields',route.guidance(q+' Single tab only.',True))

 def test_remote_enqueue(self):
  q='Build a studio desk with collections. Edit the product description and chat with the potter per collection. Include prices and an offline switch. Use localStorage as a simulated backend. Return standalone HTML.'
  h=route.guidance(q,True)
  self.assertIn('rebind handlers. Also on remote Send.',h)
  self.assertNotIn('Also on remote Send.',route.guidance(q+' Single tab only.',True))
  self.assertLessEqual(len(h),1450)

 def test_article_prose(self):
  prefix='Build a magazine desk with editor chat and an offline switch. '
  end=' Use localStorage for the backend. Return a standalone HTML file.'
  for obj in ['the article','a feature article','each magazine article','articles']:
   h=route.guidance(prefix+'Editors revise '+obj+' and chat with the author.'+end,True)
   self.assertIn('Also on remote Send.',h)
   self.assertLessEqual(len(h),1450)
  for obj in ['the article title','the article link','the article publication date','comments on articles','the article price','the article metadata']:
   self.assertNotIn('Also on remote Send.',route.guidance(prefix+'Editors revise '+obj+' and chat with the author.'+end,True))

 def test_local_body_scope(self):
  prefix='Build a writing workspace. A writer can '
  end=' and chat with the team. Include an offline switch. Use localStorage. Return standalone HTML.'
  for body in ['write a chapter','edit the manuscript','revise a document','draft a proposal']:
   self.assertIn('Also on remote Send.',route.guidance(prefix+body+end,True))
  for meta in ['edit the manuscript title','edit the product description publication date','revise a document link','edit the chapter deadline','never edit the manuscript']:
   self.assertNotIn('Also on remote Send.',route.guidance(prefix+meta+end,True))

 def test_dashboard_mix(self):
  prefix='Build an editorial dashboard with project chat. Editors can '
  end='. Add an offline switch. Store everything in IndexedDB. Return a standalone HTML page.'
  cue=route.guidance(prefix+'revise each abstract'+end,True)
  self.assertIn('Also on remote Send.',cue)
  self.assertIn('axes and units',cue)
  self.assertIn('Clear on queue commit.',cue)
  self.assertLessEqual(len(cue),1450)
  for no in ['edit the abstract title','edit the abstract deadline','edit a button wording','edit the request body','never revise an abstract']:
   self.assertNotIn('Also on remote Send.',route.guidance(prefix+no+end,True))
