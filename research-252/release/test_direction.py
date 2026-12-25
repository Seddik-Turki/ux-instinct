import unittest
from package import route
class Direction(unittest.TestCase):
 def test_rtl(self):
  for lang in ['Arabic','Hebrew','Urdu','Farsi','Pashto','RTL','right-to-left','Persian']:
   q=f'Build a chat UI with support for {lang}.'
   for token in ['dir=auto','unicode-bidi:plaintext','IME','Design first']:
    self.assertIn(token,route.guidance(q,True))
   self.assertNotIn('dir=auto',route.guidance(q))
 def test_scope(self):
  for q in ['Build a chat UI with no Arabic support.','Build a chat UI for a Persian rug store.','Build chat with Arabic numerals.','Build chat without RTL.','Build chat for Android in Urdu.','Build a Hebrew calculator.','Build a chat UI. Support Arabic later.','Build a SwiftUI chat in Hebrew.','Build an English chat UI.']:
   self.assertNotIn('dir=auto',route.guidance(q,True),q)
  self.assertIn('locale',route.guidance('Build an Arabic messaging app for invoices and payments.',True))
 def test_mixed(self):
  q='Build a project workspace to edit a lighting brief and chat with the gaffer. Include an offline switch and use localStorage as the simulated backend. Return standalone HTML. Edit quantities. Support Arabic and English.'
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for cue in ['focused field','Clear on enqueue','retired inputs','native number inputs','dir=auto','unicode-bidi:plaintext','short heights','Design first']:
   self.assertIn(cue,h)
