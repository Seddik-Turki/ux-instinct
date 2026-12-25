import sys,unittest,json,subprocess,tempfile,os,shlex
from pathlib import Path
from install import setup
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'package'))
import route
class Test(unittest.TestCase):
 def test_topics(self):
  entries=route.library()
  self.assertEqual(len(entries),91)
  self.assertEqual(len(set(x['id'] for x in entries)),91)
  for k,q in json.loads((root/'requests.json').read_text(encoding='utf8')).items():
   self.assertIn(k,route.select(q)[0])
 def test_skips(self):
  for q in ['Summarize my chat transcript','Explain autocomplete','Build a backend-only checkout service','Change only the color of a toast','Write documentation for tabs','Create a static site about video players']:
   self.assertEqual(route.prepare(q),q)
 def test_intent_and_ownership(self):
  q='Improve the tasks dashboard with bulk actions. No backend changes.'
  self.assertIn('bulk',route.select(q)[0])
  self.assertEqual(route.select('Create a backend-only API for bulk actions'),([], ''))
  self.assertEqual(route.select('Add tracing for the notification service'),([], ''))
  self.assertEqual(route.select('Fix typos in the password field label'),([], ''))
  self.assertEqual(route.select('Support reordering list items with keys')[0],['sortable'])
  self.assertEqual(route.select('Clicking outside the modal closes it unexpectedly')[0],['dialog'])
  self.assertIn('bulk',route.select('Build a toolbar with tabs, a wizard, checkout, a modal, a date picker and bulk actions')[0])
 def test_cross_app(self):
  for prompt,want in [
   ('Fix the basket drawer when I remove an item',{'checkout','undo','dialog'}),
   ('Improve chat while reading older messages',{'chat','feed'}),
   ('Build a document editor with an export dialog',{'editor','dialog'}),
   ('Add fullscreen to a model viewer',{'media'})]:
   ids,body=route.select(prompt)
   self.assertTrue(want.issubset(ids),ids)
   self.assertLessEqual(len(body),route.LIMIT)
  for q in ['Explain shopping cart removal','Translate older messages','Write documentation for fullscreen']:
   self.assertEqual(route.prepare(q),q)
  for f in ['route.py','library.json']:
   self.assertEqual((root/'package'/f).read_bytes(),(root/'ux-instinct/scripts'/f).read_bytes())
 def test_recovery_and_scope(self):
  cases=[
    ('Build a shopping cart with quantity changes, removal and checkout',{'undo','checkout'}),
    ('Create a basket with quantity controls',{'undo','checkout'}),
    ('Build an orders table with bulk status updates',{'bulk','navigation'}),
    ('Implement batch priority changes for selected tickets',{'bulk'}),
    ('Allow agents to approve multiple orders',{'bulk'}),
    ('Build an inventory dashboard with mass price edits',{'bulk'}),
    ('Build a toolbar with filters, pagination, tabs, a modal, bulk deletion and search',{'bulk','undo'}),
    ('Add item removal to a checkout flow',{'undo','checkout'})]
  for q,expected in cases:
   ids,body=route.select(q)
   self.assertTrue(expected.issubset(ids),(q,ids))
   self.assertLessEqual(len(body),1450)
   self.assertLessEqual(len(ids),4)
  for q in ['Build a backend-only service for bulk status updates','Explain basket item removal','Create a checkout without undo','Build a dashboard without bulk edits','Remove the checkout badge','Create a bulk discount calculator','Build an inventory page with background removal','Remove the coupon banner on checkout']:
   self.assertFalse(set(route.select(q)[0]) & {'undo','bulk'},q)
 def test_indirect_language(self):
  for q,key in [('Add reversible deletion to the invoice list','undo'),('Add a remove action to each row in my cart','undo'),('Change the owner of many tasks together','bulk'),('Delete selected orders','bulk')]:
   self.assertIn(key,route.select(q)[0])
  self.assertNotIn('bulk',route.select('Implement a batch processing status page for overnight jobs')[0])
 def test_principles(self):
  for q,key in [
   ('Let diners book a table for Friday','booking'),
   ('Create product details for a tea shop','purchase'),
   ('Design a welcome wizard','onboarding'),
   ('Add daily goals to the course','goals'),
   ('Implement team standings','ranking'),
   ('Create an email composer','outcome')]:
   self.assertIn(key,route.select(q)[0],q)
  for q in ['Explain onboarding','Build a backend-only API for team standings','Create a static site about streaks','Write documentation for a booking form','Build a price parser','Build a task list with priority sorting']:
   self.assertFalse(set(route.select(q)[0]) & {'booking','purchase','goals','ranking','onboarding','outcome'},q)
  q='Build a dashboard with filters, bulk status updates, cart quantity changes, removal, product details, onboarding and daily goals'
  ids,body=route.select(q)
  self.assertTrue({'bulk','undo','checkout'}.issubset(ids))
  self.assertLessEqual(len(ids),4)
  self.assertLessEqual(len(body),1450)
  self.assertEqual(set(json.loads((root/'requests.json').read_text(encoding='utf8'))),{e['id'] for e in route.library()})
 def test_limits(self):
  ids,body=route.select('Build a modal with a carousel, chat, login form, file picker and a notification')
  self.assertEqual(len(ids),4)
  self.assertLessEqual(len(body),route.LIMIT)
 def test_f(self):
  self.assertIn('media',route.select('Create a 3D website')[0])
  self.assertIn('framing',route.select('Build a 3D editor')[1])
 def test_continuity(self):
  for q in ['Build threaded discussions for a club','Build a direct messages app','Create a team chat workspace']:
   self.assertIn('pixel offset',route.select(q)[1])
  for q in ['Build a 3D material inspector','Create an interactive 3D preview','Repair orbit controls in a WebGL scene']:
   self.assertIn('pivot',route.select(q)[1])
  self.assertNotIn('pivot',route.select('Create a fullscreen video player')[1])
  for q in ['Explain 3D viewers','Write documentation for chats','Build a backend-only messaging API']:
   self.assertFalse(route.select(q)[0])
 def test_install(self):
  with tempfile.TemporaryDirectory(prefix='ux demo ') as d:
   p=Path(d)/'.codex/hooks.json';p.parent.mkdir()
   obj={'hooks':{'Stop':[]}}
   p.write_text(json.dumps(obj))
   setup(d);setup(d)
   items=json.loads(p.read_text())['hooks']['UserPromptSubmit']
   self.assertEqual(len(items),1)
   cmd=items[0]['hooks'][0]['command']
   for q in [*json.loads((root/'requests.json').read_text(encoding='utf8')).values(),'Summarize chat']:
    r=subprocess.run(cmd if os.name=='nt' else shlex.split(cmd),input=json.dumps({'prompt':q}),capture_output=True,text=True,check=True)
    self.assertEqual(json.loads(r.stdout or '{}'),route.hook(q))
   setup(d,True)
   self.assertEqual(json.loads(p.read_text()),obj)
 def test_safety(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'AGENTS.md'
   p.write_text('<!-- ux-instinct:begin -->')
   self.assertRaises(ValueError,setup,d)
   p.unlink();setup(d)
   (Path(d)/'.codex/ux-instinct/route.py').write_text('modified')
   self.assertRaises(ValueError,setup,d,True)
if __name__=='__main__':unittest.main()
