import unittest
from package import route
class Delivery(unittest.TestCase):
 def test_checks(self):
  q='Build Glasshouse, a growing log for a small plant nursery. There are three batches called Velvet Basil, Moon Fern and Silver Sage. For each batch edit the name, quantity and care instructions and chat with the greenhouse crew. Include a botanical illustration for each crop, a planting calendar and a supply estimate with pot and soil costs based on quantity and a total. The greenhouse has a connection switch for working offline and a queue for outgoing messages. Populate each batch with different care instructions, schedules and conversations. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n'
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for word in ['keep any iframe','replace matching input','without clicking','Never steal focus','direct Send click','self.origin','rebind handlers','newer drafts','source-checked']:
   self.assertIn(word,h)
  self.assertNotIn('srcdoc',route.guidance(q+' No iframes.',True))
