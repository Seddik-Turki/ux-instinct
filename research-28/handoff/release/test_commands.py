from pathlib import Path
import unittest,sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class GuideCases(unittest.TestCase):
 def test_command(self):
  for q,keys,advice in [
   ('Build a team messenger with message scheduling',{'dispatch','outcome'},'delivery races'),
   ('Build a chat with message search',{'chat','findmessage','search'},'private query'),
   ('Add file recovery to an editor',{'snapshots','reentry'},'snapshot contains'),
   ('Build a 3D assembly viewer with a linked scene tree',{'media','selectiontree','picking'},'stable object IDs'),
   ('Add box zoom to the WebGL viewer',{'framing'},'pivot')]:
   with self.subTest(q=q):
    ids,body=route.select(q)
    self.assertTrue(keys<=set(ids),ids)
    self.assertIn(advice,body)
    self.assertNotIn(advice,route.deferred(q))
    self.assertLessEqual(len(body),1450)
 def test_scope(self):
  for q,avoid in [
   ('Make a camera control panel for a webcam',{'manipulation'}),
   ('Build an editor for picking a color in 3D',{'picking'}),
   ('Add message search to the email inbox',{'findmessage','chat'}),
   ('Build a dashboard for virtual machine snapshot history',{'snapshots'}),
   ('Create a messaging tool without scheduled messages or message search',{'dispatch','findmessage'}),
   ('Create an assembly viewer without a scene tree',{'selectiontree','picking'}),
   ('Explain camera controls in a CAD viewer',{'manipulation','media'})]:
   self.assertFalse(set(route.select(q)[0])&avoid,q)



class VisiblePart(unittest.TestCase):
 def test_compound(self):
  q='Build a 3D assembly viewer with a scene tree, entity picking, camera controls and Fit All.'
  ids,body=route.select(q)
  self.assertEqual(set(ids),{'selectiontree','framing','picking','media'})
  for phrase in ('geometry itself','lost capture','orbit','fullscreen'):
   self.assertIn(phrase,body)
   self.assertNotIn(phrase,route.deferred(q))
  self.assertLessEqual(len(body),1450)

class OlderTab(unittest.TestCase):
 def test_saves(self):
  for q in ['Build an editor that saves as you type','Create an offline notebook with background sync','Fix the writing app that loses my last words','Build a document editor with automatic saving']:
   self.assertIn('edits',route.select(q)[0],q)
  for q in ['Build a document editor without autosave','Explain automatic saving in an editor','Build a background sync monitor','Create a static page about delayed saves']:
   self.assertNotIn('edits',route.select(q)[0],q)
 def test_stale(self):
  q='Build a team chat with message search and scheduled messages'
  ids,body=route.select(q)
  self.assertIn('revive canceled',body)
  self.assertIn('findmessage',ids)
  self.assertLessEqual(len(body),1450)

class Overlap(unittest.TestCase):
 def test_shared(self):
  for q in ['Build an editor with autosave','Build a messenger with scheduled messages and message search','Create a writing app with file recovery from snapshots and sync history']:
   ids,body=route.select(q)
   self.assertIn('shared lock',body)
   self.assertLessEqual(len(body),1450)
   self.assertNotIn('shared lock',route.deferred(q))
 def test_visible(self):
  ids,body=route.select('Build a 3D viewer with a scene tree and Fit All.')
  self.assertIn('silhouette',body)

class QuietAfterEdit(unittest.TestCase):
 def test_quiet(self):
  for q in ['Build a team document editor with version history','Create an editor with file recovery from snapshots and sync history','Build a notebook that saves as you type']:
   ids,body=route.select(q)
   self.assertIn('zero idle writes',body)
   self.assertLessEqual(len(body),1450)

class CopyLabels(unittest.TestCase):
 def test_duplicate(self):
  q='Build a notebook editor with file recovery from snapshots and sync history'
  ids,body=route.select(q)
  for phrase in ('identical titles and timestamps','zero idle writes','Reopen both by ID'):
   self.assertIn(phrase,body)
   self.assertNotIn(phrase,route.deferred(q))
  self.assertLessEqual(len(body),1450)

class ReturnAfterSend(unittest.TestCase):
 def test_origin(self):
  for prompt in ['Build a team messenger with scheduled messages and message search','Create a chat with offline sending and attachments']:
   ids,body=route.select(prompt)
   self.assertIn('original room',body)
   self.assertIn('draft revision',body)
   self.assertLessEqual(len(body),1450)
 def test_contrast(self):
  ids,body=route.select('Build a 3D scene viewer with scene tree, picking and Fit All')
  self.assertIn('contrasting outline',body)
  self.assertNotIn('contrasting outline',route.select('Build a chat with a tree of replies')[1])
