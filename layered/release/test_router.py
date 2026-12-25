"""Check hook installation, selection, limits and scaling locally."""
from pathlib import Path
import unittest,tempfile,time,statistics as st,subprocess,sys,json
from install import setup
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
cases=['Build a paginated record list','Fix my bulk save form','Build a video player','Implement a chat composer','Create a modal','Implement a tablist','Fix autocomplete','Implement a file upload','Make a kanban board','Implement a carousel','Build a date picker','Design a shopping cart','Add a context menu','Build an interactive map','Add a toast','Build a login form']
class Router(unittest.TestCase):
 def test_topics(self):
  entries=route.library()
  self.assertEqual(len(entries),len(cases))
  for q,e in zip(cases,entries):
   self.assertIn(e['id'],route.select(q)[0],q)
 def test_phrasing(self):
  for q,topic in [('Create a 3D website','media'),('Add a full screen button','media'),('Build settings tabs','tabs'),('Let people upload a file','upload'),('Build a login page','auth')]:
   self.assertIn(topic,route.select(q)[0])
 def test_multiple(self):
  names,text=route.select('Implement a chat composer with an upload files modal')
  self.assertEqual(set(names),{'chat','upload','dialog'})
  self.assertLessEqual(len(text),route.LIMIT)
 def test_skip(self):
  for q in ['Create a static page about dashboard metrics','Explain Go concurrency','backend-only save handler','Translate a chat transcript','Style this gallery, CSS only','Write a shell script for backups']:
   self.assertEqual(route.hook(q),{})
 def test_bound(self):
  names,text=route.select(' '.join(cases))
  self.assertLessEqual(len(text),route.LIMIT)
  self.assertLessEqual(len(names),3)
 def test_prompt(self):
  msg='Fix chat in secret-project-342'
  self.assertNotIn('secret-project',route.prepare(msg)[:-len(msg)])
  self.assertEqual(route.prepare('Static page'),'Static page')
 def test_hook(self):
  with tempfile.TemporaryDirectory(prefix='hook test ') as d:
   p=Path(d)/'.codex/hooks.json'
   p.parent.mkdir()
   orig={'hooks':{'Stop':[{'hooks':[]}]}}
   p.write_text(json.dumps(orig))
   setup(d);setup(d)
   events=json.loads(p.read_text())['hooks']['UserPromptSubmit']
   self.assertEqual(len(events),1)
   for q in cases+['static page']:
    command=events[0]['hooks'][0]['command']
    import os,shlex
    result=subprocess.run(command if os.name=='nt' else shlex.split(command),input=json.dumps({'prompt':q}),text=True,capture_output=True,check=True)
    self.assertEqual(json.loads(result.stdout or '{}'),route.hook(q))
   setup(d,True)
   self.assertEqual(json.loads(p.read_text()),orig)
 def test_conflict(self):
  with tempfile.TemporaryDirectory() as d:
   (Path(d)/'AGENTS.md').write_text('<!-- ux-instinct:begin -->')
   with self.assertRaises(ValueError):setup(d)
 def test_edit(self):
  with tempfile.TemporaryDirectory() as d:
   setup(d)
   (Path(d)/'.codex/ux-instinct/library.json').write_text('[]')
   with self.assertRaises(ValueError):setup(d,True)
if __name__=='__main__':unittest.main()
