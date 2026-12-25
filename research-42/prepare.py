from pathlib import Path
root=Path(__file__).resolve().parent
s=(root.parent/'research-41/build.py').read_text()
prefix=s[:s.index('for folder in')].replace('research-39','research-41').replace('2.13.0','2.13.1').replace('32d5bdc32df0fc14e02a0309b2d159fb15ac3db4bc0fb17281a1c0d78eaa7518','5c04fdf6780232391389e7757c8e588e43f779a13a311623a2c10dede1a561c1')
suffix=s[s.index('sys.path[:0]'):].replace('2.13.1','2.13.2')
patch="""for card in a:
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record. Under a shared lock reread and compare base revision. Merge disjoint edits or save a conflict copy. Keep other records and newer typing on failure. Never echo saves. Edit in two tabs before autosave. Reopen both via UI. Check zero idle writes.'
for folder in ('package','ux-instinct/scripts'):
 path=release/folder/'route.py'
 route_text=path.read_text(encoding='utf8')
 route_text=route_text.replace('Check success first. Simulate failures only in tests, never in the default flow.','Test startup and success. Simulate failures only in tests, never on launch.')
 route_text=route_text.replace('two.person|conversation|send|private|team|composer|threaded','two.person|conversation|send|private|team|staff|composer|threaded')
 route_text=route_text.replace(" if has(r'writing (?:workspace|app)|notebook|editor|journal|composer|word processor|document|manuscript',text) and requested(", " if not has(r'(?:report|chart|graph|dashboard) (?:about|on|of|showing) (?:how often|how frequently|the frequency)',text) and has(r'writing (?:workspace|app)|notebook|editor|journal|composer|word processor|document|manuscript',text) and requested(")
 path.write_text(route_text,encoding='utf8',newline='\\n')
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\\n',encoding='utf8',newline='\\n')
p=release/'ux-instinct/SKILL.md'
p.write_text(p.read_text(encoding='utf8').replace('Verify the ordinary success path first.', 'Load the final artifact in a clean browser when available. Check startup errors and perform the primary action. Repeat after the last change. If the app stores a recovery copy, close all tabs and open that copy through normal navigation. Verify its contents.'),encoding='utf8',newline='\\n')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write('''
class Recoverability(unittest.TestCase):
 def test_reopen(self):
  ids,body=route.select('Build a writing workspace that saves while I type.')
  for part in ('shared lock','conflict copy','Reopen both via UI','Test startup and success'):self.assertIn(part,body)
 def test_staff(self):
  self.assertIn('chat',route.select('Create a staff DM window for event organizers')[0])
  self.assertNotIn('edits',route.select('Build a report on how often the editor saves notes while I type.')[0])
''')
"""
(root/'build.py').write_text(prefix+patch+suffix)

