from package import route
import unittest
class SortableProse(unittest.TestCase):
 def test_signal(self):
  for field in ('podcast script','screenplay','voiceover script','article body','production notes'):
   q='Build a workspace to edit the '+field+' and chat with teammates. Reorder scenes with drag and drop. Include offline chat and a message outbox. Use localStorage. Standalone HTML.'
   h=route.guidance(q,True)
   for word in ['keyboard moves','focused field','source-checked','Queue once']:self.assertIn(word,h,field)
   self.assertLessEqual(len(h),1450)
 def test_exclusions(self):
  for action in ['edit the deployment script','edit a host script for Linux','edit presenter script metadata','view the presenter script','edit the voiceover script without chat','edit the host script in a read-only dashboard']:
   q='Build a workspace to '+action+' and chat. Reorder scenes with drag and drop.'
   self.assertFalse(route.writing_with_chat(q,['chat','sortable']),action)
