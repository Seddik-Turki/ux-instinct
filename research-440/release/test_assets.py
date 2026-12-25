from package import route
import unittest
class InsideApp(unittest.TestCase):
 def test_per_item(self):
  for obj in ['each piece','every piece','each issue','every recipe','each new product']:
   for art in ['an original studio illustration, a price and a SKU.', 'a small illustration.', 'an illustration of the item.', 'an illustration and dimensions.']:
    q='Build a catalogue desk. Edit descriptions and chat with the photographer. Give '+obj+' '+art+' Include an offline switch. Use localStorage. Return standalone HTML.'
    with self.subTest(q=q):
     s=route.guidance(q,True)
     self.assertIn('Scope undo and redo to the focused field',s)
     self.assertIn('Keep mounted on switch',s)
     self.assertLessEqual(len(s),1450)
 def test_visual_only(self):
  for q in ['Create an illustration of a website to edit descriptions and chat with the photographer.', 'Illustration of a shop that lets you edit product descriptions and chat with the photographer.', 'Draw an illustration showing an app where users edit descriptions and chat with the photographer.', 'Build a tutorial. Give each lesson an illustration of an editor where users edit descriptions and chat.', 'Build a catalogue desk. Edit descriptions and chat with the photographer. Give every piece an illustration of the chat interface.', 'Build a catalogue. Give each item an illustration. Users can view the description and chat with the illustrator.', 'Build a landing page for an app to edit descriptions and chat. Give every piece an illustration.', 'Build a catalogue desk. Edit descriptions and chat with the photographer. Give every piece an illustration showing the editor.', 'Build a catalogue desk. Edit descriptions and chat with the photographer. Give each piece an editor illustration.']:
   with self.subTest(q=q):
    self.assertNotIn('Scope undo and redo to the focused field',route.guidance(q+' Use localStorage. Return standalone HTML.',True))

