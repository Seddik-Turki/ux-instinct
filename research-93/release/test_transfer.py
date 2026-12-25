from pathlib import Path
import importlib.util,unittest,shlex
root=Path(__file__).resolve().parent
def load(path):
 spec=importlib.util.spec_from_file_location("selector",root/path/"route.py")
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
class Transfer(unittest.TestCase):
 def test_activation(self):
  a,b=load("package"),load("ux-instinct/scripts")
  for task,topics,rule in [
    ("Build a local chat simulator with a connection toggle and use localStorage as the backend.",["chat","outbox"],"unchanged draft"),
    ("Build a diary where I can write daily entries.",["editor","reentry"],"completed revision"),
    ("Make a 3D stage designer and move lights around.",["manipulation","media"],"one scene undo step"),
    ("Build a manuscript editor with proposed edits and version history.",["reviewedits","versions"],"proposal status")]:
   with self.subTest(task=task):
    ids,body=a.select(task)
    self.assertEqual((ids,body),b.select(task))
    self.assertTrue(set(topics)<=set(ids))
    self.assertIn(rule,body)
    self.assertLessEqual(len(body),1450)
    hint=a.deferred(task)
    self.assertEqual(hint,b.deferred(task))
    self.assertIn('If tools fail',hint)
    self.assertLess(len(hint),600)
    args=shlex.split(hint.split(chr(96))[1])[3:]
    self.assertEqual(a.render(ids,'--scene' in args,detail=args),(ids,body))
 def test_neighbors(self):
  a=load("package")
  for task,avoid in [
    ("Fix the backend for a local chat.","chat"),
    ("Make a group chat without a connection toggle.","outbox"),
    ("Create a read-only journal archive.","editor"),
    ("Build a 3D planner where dragging only rotates the camera.","manipulation"),
    ("Make a static infographic of a 3D stage where visitors move chairs.","manipulation")]:
   self.assertNotIn(avoid,a.select(task)[0])

