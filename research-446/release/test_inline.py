import unittest, tempfile,json,subprocess,sys
from pathlib import Path
from unittest.mock import patch
from package import route
import install
class Inline(unittest.TestCase):
 def test_quiet(self):
  self.assertEqual(route.hook('Explain prime numbers',True),{})
 def test_scope(self):
  for ids,scene,flags,short in [(['editor','edits','versions'],False,[],True),(['chat','outbox'],False,[],True),(['media','manipulation'],True,[],True),(['chat','outbox'],False,['--files'],False),(['chat','outbox'],False,['--thread'],False),(['media','manipulation'],False,[],False),(['editor'],False,[],False)]:
   with patch.object(route,'plan',return_value=(ids,None,scene,flags)):
    self.assertEqual(route.guidance('private',True)!=route.deferred('private'),short)
    self.assertNotIn('private',route.guidance('private',True))
 def test_setup(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'.codex/hooks.json'
   install.setup(td,inline=True)
   before=p.read_bytes()
   self.assertIn(' hook-inline',json.loads(before)['hooks']['UserPromptSubmit'][0]['hooks'][0]['command'])
   self.assertEqual(install.setup(td,inline=True),'Already installed')
   with self.assertRaises(ValueError):install.setup(td)
   self.assertEqual(before,p.read_bytes())
   install.setup(td,remove=True)
   self.assertFalse(p.exists())

