from package import route
import unittest
class ProjectHistory(unittest.TestCase):
 def test_other_project(self):
  for q in ['Build Marquee, the programming office for a short film festival. There are three screenings called Night Bus, Side Streets and Wild Water. Give each screening original poster artwork, a venue, a date and time, and a programme of films with titles, directors and runtimes. The programmer can change the order of the films, edit the programme essay and chat with the projectionist for each screening. Include an offline switch and a message outbox. Populate the programmes, essays and conversations with realistic material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.', 'Build Palabra, a literary translation desk for an independent publisher. The book has three chapters called The Orchard, Low Tide and Glass Houses. In each chapter the translator reads a Spanish passage, edits the English translation and chats with the copy editor. Include chapter navigation, word counts, a terminology glossary and an offline switch. Populate the book and conversations with original material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n']:
   h=route.guidance(q,True)
   self.assertIn('one titled srcdoc iframe each per project',h)
   self.assertLessEqual(len(h),1450)
 def test_existing_editors(self):
  for name in ['ProseMirror','contenteditable','Tiptap','CodeMirror','Monaco']:
   q='Build standalone HTML to edit translations and chat using '+name+'.'
   self.assertNotIn('one titled srcdoc iframe',route.guidance(q,True))
