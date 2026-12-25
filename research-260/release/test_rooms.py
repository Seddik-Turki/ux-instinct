from package import route
import unittest
class Rooms(unittest.TestCase):
 def test_chat_room(self):
  for name in ['chapter','caption','subtitle','translation','book','lyric','poetry','screenplay']:
   for label in ['team chat','a chat room','a live chat room']:
    q=f'Create a workspace with a {name} editor and {label}.'
    self.assertIn('focused field',route.guidance(q,True),q)
 def test_person(self):
  for q in ['Build chat for hiring a translation editor.','Build chat to contact a book editor.','Build a chat room for each manuscript, no manuscript editor.','Build an activity feed, a caption editor and a chat room.','Draft an essay and chat with the team.','Create a shell script to chat with the editor.','Build a chat UI with a disabled caption editor.']:
   self.assertNotIn('focused field',route.guidance(q,True),q)
 def test_requested_tool(self):
  for q in ['Build an app to draft an essay and chat with the team.','Build a tool to write a script and chat with the director.','Build a shared editor for subtitles and live chat.','Make a chat with a document editor pane.']:
   self.assertIn('focused field',route.guidance(q,True),q)
