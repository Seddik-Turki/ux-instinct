import unittest
from package import route
class Tabs(unittest.TestCase):
 def test_separate_documents(self):
  q='Create Quire, a manuscript editor for a small literary journal. Include two short pieces titled Salt Line and Low Light, with Salt Line open. Each has a title and a plain text body, a word count, autosave and a list of saved versions. Writers can save a version. Use localStorage as the backend and a textarea for the body. Return a complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  h=route.guidance(q,True)
  self.assertIn("changed document",h)
  self.assertIn("IME preedit",h)
  self.assertIn("checks ",route.guidance(q))
  self.assertNotIn("stale collection",route.guidance("Build a 3D room planner. Drag furniture across the floor.",True))
