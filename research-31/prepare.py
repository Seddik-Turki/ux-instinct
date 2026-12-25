from pathlib import Path
prev=Path('../research-30')
s=(prev/'build.py').read_text(encoding='utf8')
head=s[:s.index('route=')].replace('research-29','research-30').replace('v2.10.6','v2.11').replace('a967da78b49251d54289208aea0b4c24c049dc5cc4d15823aa0fc99091954d4e','9240b92afca086e6b8c9211a09258860fa47e81d459d468870fde0e647e57ef4')
body="""for card in a:
 if card['id']=='framing':
  card['text']='Fit off-center bounds to usable viewport, aspect, projection and clipping. On phones check small parts after explosion. Use available space and retain precise list selection. Orbit around the intended pivot. Preserve target on orientation changes. Cancel stale easing on input. Return to overview with selection and geometry intact.'
 if card['id']=='reviewedits':
  card['text']='Track anchors through insertions and duplicate text. Flag lost targets. Apply only the chosen edit. Keep author and location. Return focus to edited text. Test Ctrl/Cmd+Z immediately after accept or reject, then redo. Restore text, anchor and proposal status together. Also type, undo typing, undo review. Offer contextual touch undo.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\\n',encoding='utf8',newline='\\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\\n') as f:
 f.write('''
### Undo before typing

An accept or reject button can disappear while focused. Put the caret back in the affected passage as part of the same action. Use an existing toolbar or edit menu for a reversible touch action. Keep the resting page unchanged. Check the shortcut immediately, without clicking the editor first. Then type and undo twice. Redo twice. Verify the other proposal and earlier text survive, including duplicate phrases. Switch documents and check history isolation. Keep shortcuts scoped to their owner.
''')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\\n') as f:
 f.write('''
class DecisionFocus(unittest.TestCase):
 def test_small_parts(self):
  ids,body=route.select('Build a 3D exploded view of a mechanical assembly with a parts tree and fullscreen.')
  for s in ('small parts','precise list selection','pivot','fullscreenchange'):
   self.assertIn(s,body)
  self.assertLessEqual(len(body),1450)
 def test_focus_before_followup(self):
  ids,body=route.select('Build a document editor with inline suggestions, accept and reject, and autosave.')
  for s in ('Return focus','immediately after accept or reject','contextual touch undo','undo typing, undo review'):
   self.assertIn(s,body)
  self.assertLessEqual(len(body),1450)
''')
"""
tail=s[s.index('sys.path[:0]'):].replace('v2.11','v2.11.1')
Path('build.py').write_text(head+body+tail,encoding='utf8')


