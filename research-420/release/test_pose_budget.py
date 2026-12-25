import unittest
from package import route
class Budget(unittest.TestCase):
 def test_combined(self):
  brief, extras = ("Build Triptych, a packaging studio's design review tool for folding presentation cases. It has three products called Ember, Cove and Moss. Each product has an open 3D case with a central tray and independently hinged left and right covers. Designers can drag either cover to rotate it around its hinge, set the two fold angles in degrees and orbit the view. Start with Ember in a three-quarter view, both covers half open. Each product also has editable inside cover copy, editable packing instructions, saved editions of those two texts that the designer can restore, and a team chat with the printer. Invent the product details, writing and conversation. Use localStorage. Return one self-contained standalone HTML file in a single fenced HTML block. No external resources or network calls. Use only this synthetic brief. This is a code-only reply. Do not use tools or run commands.", ['Offline outbox and queued messages.', 'Threaded replies.', 'File attachments.'])
  for bits in range(8):
   q=brief.replace('Invent',' '.join(t for i,t in enumerate(extras) if bits & 1<<i)+' Invent')
   s=route.guidance(q,True)
   self.assertLessEqual(len(s),route.LIMIT)
   for token in ['Restore text editions','Arrow keys','Escape','Send once','split','BOTH','local typing','Keep focus','immediate Ctrl+Shift+Z']+[t for i,t in enumerate(['durable','reply IDs','file picker']) if bits & 1<<i]:self.assertIn(token,s)
