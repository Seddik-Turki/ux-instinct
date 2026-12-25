from pathlib import Path
root=Path(__file__).resolve().parent
source=(root.parent/'research-37/build.py').read_text(encoding='utf8')
s=source[:source.index("for card in a:")].replace('research-36','research-38').replace('2.12.1','2.12.2').replace('6d1dbba1699ff44ad259f472143dfb6cb23bb0e40764b5deecaf501bae93e8ad','201e7d9d07f24e64cc9bc01dcc934069bc861ecce3f98bda33ca4c8d8d1b0449')
s+="""cards=json.loads((root/'candidate.json').read_text(encoding='utf8'))
for card in a:
 if card['id'] in cards:card['text']=cards[card['id']]
"""
s+=source[source.index('for folder in'):source.index("with (release/'ux-instinct/references")]
s+="""with (release/'ux-instinct/references/continuity.md').open('a',encoding='utf8') as f:
 f.write('''
### Preserve established keyboard behavior

Use the existing composer setting, visible hint and handler. Check the same keys before and after narrowing the window. If Enter creates a line and Ctrl or Cmd plus Enter sends, retain both paths. Simulate a composing keystroke and a 229 event. Verify that neither sends. Avoid adding preferences or reminders to the resting design.

### Competing saves

Open the same record twice. Type at opposite ends before either autosave finishes. Repeat in reverse order. Close both and reopen. Check that both edits survive. Repeat with competing replacements of the same word. Within a transaction or shared lock compare the saved revision to the edit base. Preserve incompatible work as an accessible recovered copy or let the user resolve it before closing. Avoid guessing when anchors or rich text ranges are ambiguous. A warning alone cannot recover the text. A failed write must leave an editable draft and an honest save state. Retry without duplicating the copy.
''')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write('''
class Preservation(unittest.TestCase):
 def test_binding(self):
  ids,t=route.select("Build a production messenger with channels, message replies, an outbox and a compact rundown.")
  for signal in ('configured keys','at every width','original room','reply ID','229','operation ID','draft revision'):
   self.assertIn(signal,t)
  self.assertLessEqual(len(t),1450)
 def test_competing(self):
  ids,t=route.select("Build an editing desk for three cookbook recipes with editable method text, reviewer suggestions with accept and reject, and autosave.")
  for signal in ('base revision','conflict copy','two tabs','zero idle writes','proposal status','older acknowledgement','independent history'):
   self.assertIn(signal,t)
  self.assertLessEqual(len(t),1450)
''')
"""
s+=source[source.index('sys.path[:0]'):].replace('2.12.2','2.13.0')
(root/'build.py').write_text(s,encoding='utf8')
