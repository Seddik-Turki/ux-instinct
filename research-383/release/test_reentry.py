from pathlib import Path
import unittest,sys,subprocess,re
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'package'))
import route

class Reentry(unittest.TestCase):
 def test_deferred_context(self):
  for prompt,keys,signal in [
   ('Let people edit the last message in team chat',{'correction','chat'},'expired permission'),
   ('Build a messenger with message forwarding',{'forwarding','chat'},'sharing rights'),
   ('Build a chat with queued messages and attachments',{'outbox','chat'},'picked files'),
   ('Build a manuscript editor with inline comments',{'reviewedits','editor'},'duplicate text'),
   ('Let me restore a previous revision in the text editor',{'versions','editor'},'durably saved'),
   ('Build a form users can finish later',{'reentry'},'account'),
   ('Add clickable parts to a 3D viewer',{'picking','media'},'after drag'),
   ('Add a navigation cube to a CAD viewer',{'framing','media'},'pivot')]:
   with self.subTest(prompt=prompt):
    ids,body=route.select(prompt)
    self.assertTrue(keys<=set(ids),ids)
    self.assertIn(signal,body)
    cmd=route.deferred(prompt)
    self.assertNotIn(signal,cmd)
    args=re.search(r'route\.py. checks ([^' + chr(96)+r']+)',cmd)[1].split()
    result=subprocess.check_output([sys.executable,str(ROOT/'package/route.py'),'checks',*args],encoding='utf8')
    self.assertEqual(result.strip(),body)
 def test_near_miss(self):
  for q in ['Build a 3D viewer without box selection or camera presets','Create a drawing tool with object picking','Build a music player with track changes on shuffle','Write documentation for draft recovery','Build a chat without message forwarding','Fix the pricing table after refresh','Add message delivery costs to the calculator']:
   self.assertFalse(set(route.select(q)[0]) & set('correction forwarding outbox reviewedits versions reentry picking framing'.split()),q)
 def test_normal_delivery(self):
  q='Build a group messenger that works offline with a message outbox.'
  keys,body=route.select(q)
  self.assertIn('outbox',keys)
  self.assertIn('Deliver once on a normal reconnect',body)
  self.assertIn('only in tests',body)
  self.assertLessEqual(len(body),1450)
 def test_document_suggestions(self):
  q='Build a manuscript editor with inline suggestions.'
  self.assertNotIn('suggestions',route.select(q)[0])
  self.assertIn('reviewedits',route.select(q)[0])
  self.assertIn('suggestions',route.select(q+' Include a recipient combobox.')[0])
 def test_mixed(self):
  for q in ['Build a shared document editor with version history, tracked changes, inline comments, a toolbar and a dialog','Build a chat with message forwarding, offline chat, queued messages, message recall, attachments and threaded replies','Build a 3D editor with transform gizmo, orbit controls, object picking and camera presets']:
   ids,body=route.select(q)
   self.assertGreaterEqual(len(ids),3)
   self.assertLessEqual(len(ids),4)
   self.assertLessEqual(len(body),1450)

