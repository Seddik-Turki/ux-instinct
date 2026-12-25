from pathlib import Path
s=Path('build.py').read_text()
i=s.index("for prefix in")
s=s[:i]+'''assert s.count('|migration|sql|script|python|tests? for')==1
s=s.replace('|migration|sql|script|python|tests? for',r'|migration|sql|script(?! editor\\b)|python|tests? for')
data['test_mixed_workflows.py']=b"""import unittest
from package import route
class Workflows(unittest.TestCase):
 def test_radio(self):
  for brief in ['Producers write scripts and revisit previous versions.', 'Each show has editable notes and revision history.', 'Let hosts edit the running order and browse saved versions.']:
   msg='Build a standalone HTML radio workspace. '+brief+' Add chat with offline messages. Use localStorage and two textareas.'
   self.assertIn('Archive current notes',route.guidance(msg,True))
 def test_script_editor(self):
  msg='Create a script editor in HTML with prior revisions of the script, team chat and offline sending. Use localStorage.'
  self.assertIn('Archive current notes',route.guidance(msg,True))
 def test_skip(self):
  for brief in ['Write a script to migrate localStorage records for offline chat.', 'Build a promotional page for a script editor with version history and team chat.', 'Build a script editor with team chat and no version history.', 'Build a photo editor with version history and offline chat.']:
   self.assertNotIn('Archive current notes',route.guidance(brief+' Use localStorage.',True))
"""
'''+s[i:]
Path('final_build.py').write_text(s)
