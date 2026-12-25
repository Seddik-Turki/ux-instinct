import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class Preedit(unittest.TestCase):
 def test_composer(self):
  for q in ['Build a team chat with a composer.', 'Build a team messenger that queues messages until the connection returns.']:
   ids,body=route.select(q)
   self.assertIn('chat',ids)
   for s in (body,route.deferred(q)):
    self.assertIn('IME preedit local',s)
    self.assertIn('Never sync',s)
   for s in ['229','draft revision','configured keys','original room','reload support','Protect composition']:self.assertIn(s,body)
 def test_scope(self):
  for q in ['Build a text editor with version history.', 'Build a 3D stage with draggable lights.', 'Write documentation about team chat.']:
   ids,body=route.select(q)
   self.assertFalse({'chat','outbox'} & set(ids))
   self.assertNotIn('IME preedit local',route.deferred(q))
   if 'text editor' in q:
    self.assertIn('Exclude IME preedit',body)
    self.assertIn('native undo',body)
   else:
    self.assertNotIn('IME preedit',route.deferred(q))
 def test_context(self):
  for phrase in ['messenger bags','chat notification sounds','chat volume','chat transcripts']:
   q='Build a page for '+phrase
   self.assertNotIn('chat',route.select(q)[0])
   self.assertIn('chat',route.select(q+' and add a live chat widget.')[0])
