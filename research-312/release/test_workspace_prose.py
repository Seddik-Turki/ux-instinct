from package import route
import unittest
class WorkspaceProse(unittest.TestCase):
 def test_writing(self):
  for field in ('meeting minutes','liner notes','observations','object captions','exhibit captions'):
   h=route.guidance('Build an app to edit '+field+' and chat with the team. Reorder tracks.',True)
   self.assertIn('focused field',h,field)
   self.assertIn('keyboard moves',h,field)
 def test_negative(self):
  for msg in ['edit a message about observations','read meeting minutes','edit the liner notes font','edit exhibit caption layout','edit the object caption length','write a message about the exhibit caption']:
   h=route.guidance('Build an app to '+msg+' and chat. Reorder tracks.',True)
   self.assertNotIn('focused field',h,msg)
