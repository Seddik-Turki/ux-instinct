import unittest
from package import route
class Quantity(unittest.TestCase):
 def test_scope(self):
  q="Build Culture Club, a test kitchen's recipe notebook. The team works on three recipes called Ember Loaf, Lemon Cloud and Garden Tart. For each recipe, cooks edit the title, yield and method, scale ingredient quantities to the selected yield and chat about the next batch. Include an Online / Offline switch and an outgoing message queue. Populate each recipe with distinct ingredients, instructions and a conversation. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project."
  h=route.guidance(q,True)
  for s in ['native number inputs','Up/Down','never use contentDocument','source-checked','these two only']:
   self.assertIn(s,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('native number inputs',route.guidance('Build a newsroom with team chat. Edit the headline and article body.',True))
  self.assertNotIn('srcdoc',route.guidance(q.replace('standalone',''),True))
