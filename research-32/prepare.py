from pathlib import Path
s=Path('../research-31/build.py').read_text(encoding='utf8')
s=s.replace("prev=root.parent/'research-30'","prev=root.parent/'research-31'").replace("'UX-Instinct-v2.11.zip'","'UX-Instinct-v2.11.1.zip'").replace('9240b92afca086e6b8c9211a09258860fa47e81d459d468870fde0e647e57ef4','33e3f6c5e81838276fd9e5814d3932a5d1991c02aacbd554e763eaa36b084fa9').replace("archive=Path(tmp)/'UX-Instinct-v2.11.1.zip'","archive=Path(tmp)/'UX-Instinct-v2.11.2.zip'")
s=s[:s.index(" if card['id']=='framing'")]+""" if card['id']=='reviewedits':
  card['text']='Track anchors through duplicate text. Flag lost targets. After autosave resolve by document and proposal ID. Keep author and location. Return focus. Test Ctrl/Cmd+Z immediately after accept or reject, then redo. Restore text, anchor and proposal status together. Type, undo typing, undo review. Offer contextual touch undo.'
"""+s[s.index('for folder in'):]
s=s[:s.index('### Undo')]+"""### Accept after a save

A save can replace document objects while a visible button still references the old proposal. Resolve its stable ID within the original document at action time. Recheck the current range, version and expected text. Stop on conflict. Commit text and proposal status atomically. Try prefixing the passage with a duplicate phrase. Accept once before autosave and once after it on fresh copies. Check that the intended occurrence alone changes, the right proposal closes and reload agrees. Repeat with rejection and keyboard undo.
"""+s[s.index("''')\nwith (release/'test_commands"):]
s=s[:s.index('class DecisionFocus')]+"""class SavedProposal(unittest.TestCase):
 def test_resolution(self):
  ids,body=route.select('Build a document editor with inline suggestions, accept and reject, and autosave.')
  self.assertIn('After autosave resolve by document and proposal ID',body)
  self.assertIn('proposal status',body)
  self.assertLessEqual(len(body),1450)
"""+s[s.index("''')\nsys.path[:0]"):]
Path('build.py').write_text(s,encoding='utf8')
