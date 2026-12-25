from pathlib import Path
old=Path('../research-140/build.py').read_text()
s=old[:old.index('import re')].replace('research-137','research-140')+r"""anchor=" return stage+'Then, before finishing, apply this when relevant. '+cue+"
assert src.count(anchor)==1
extra=''' if prose_list(text) and not has(r'textareas?',text) and standalone and plain:
  cue=cue.replace('Scope undo and redo to the focused field and project, even with empty history. Keep native typing, selection and IME composition. Switch projects mid-draft and return. Never mix fields or revive a sent message with undo. Keep unsent edits on failure. Only clear the sent revision after success. ', 'Keep native typing, selection and IME. Scope undo and redo to the focused field and project, even with empty history. Switch mid-draft and return. On success replace only the matching composer and rebind handlers. Never revive a sent message. Preserve failed and newer drafts. ')
  cue=cue.replace('Type in both. Undo prose then chat. Redo both. Check focus and values via browser Undo and shortcuts separately.', 'Undo prose then chat, redo both via browser Undo and shortcuts separately.')
  cue=cue.replace('If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument.', 'If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument. Check self.origin in srcdoc. Use direct Send click handlers.')
  cue=cue.replace('Save only changed fields by project, including on close. Exclude IME preedit. Recover confirmed text on reopen without overwriting a newer draft in another tab.', 'Save changed fields per project on close too. Exclude preedit. Restore confirmed edits. Preserve newer drafts across tabs.')
  cue=cue.replace('With offline banners visible, click Send at its center. Keep footers clear of controls and totals at short heights.', 'Offline, click Send at its center. Verify delivery on reconnect. Keep controls and totals clear at short heights.')
'''
src=src.replace(anchor,extra+anchor)
"""+old[old.index("for n in ['package/route.py'"):old.index("from check import cases")].replace('2.17.26','2.17.27').replace('2.17.25','2.17.26')+"""data['test_delivery_boundary.py']=('''import unittest
from package import route
class Delivery(unittest.TestCase):
 def test_checks(self):
  q='''+repr(Path('../research-139/brief.txt').read_text())+'''
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for word in ['direct Send click','self.origin','rebind handlers','newer drafts','source-checked']:
   self.assertIn(word,h)
  self.assertNotIn('srcdoc',route.guidance(q+' No iframes.',True))
''').encode()
"""+old[old.index("dest="):].replace('2.17.26','2.17.27')
Path('build.py').write_text(s)



