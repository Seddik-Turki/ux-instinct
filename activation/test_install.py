"""Exercise installer in temporary project folders only."""
from pathlib import Path
import install, package, tempfile, unittest
class Install(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory()
  self.root=Path(self.tmp.name)
  self.base,self.agent,self.manifest=install.paths(self.root)
 def tearDown(self): self.tmp.cleanup()
 def test_empty(self):
  install.deploy(self.root)
  self.assertEqual(self.agent.read_bytes(),(package.HERE/'package'/'project.md').read_bytes())
  self.assertEqual((self.base/'SKILL.md').read_bytes(),(package.HERE/'package'/package.NAME/'SKILL.md').read_bytes())
  install.remove(self.root)
  self.assertFalse(self.base.exists() or self.agent.exists())
 def test_preserve(self):
  original='Existing instructions\r\néé'.encode()
  self.agent.write_bytes(original)
  install.deploy(self.root)
  install.deploy(self.root)
  self.assertEqual(self.agent.read_bytes().count(package.START.encode()),1)
  with self.agent.open('ab') as f:f.write(b'\nLater instructions')
  install.remove(self.root)
  self.assertEqual(self.agent.read_bytes(),original+b'\nLater instructions')
 def test_skill_only(self):
  install.deploy(self.root,False)
  self.assertFalse(self.agent.exists())
  install.remove(self.root)
 def test_edited(self):
  install.deploy(self.root)
  self.agent.write_bytes(b'edit')
  with self.assertRaises(ValueError):install.remove(self.root)
  self.assertEqual(self.agent.read_bytes(),b'edit')
 def test_old(self):
  (self.base.parent/'ux-instinct').mkdir(parents=True)
  with self.assertRaises(ValueError):install.deploy(self.root)
  self.assertFalse(self.agent.exists())
 def test_preexisting(self):
  self.base.mkdir(parents=True)
  with self.assertRaises(ValueError):install.deploy(self.root)
  self.assertFalse(self.agent.exists())
 def test_size(self):
  self.agent.write_bytes(b'ab'*15999)
  with self.assertRaises(ValueError):install.deploy(self.root)
  self.assertFalse(self.base.exists())
if __name__=='__main__':unittest.main()
