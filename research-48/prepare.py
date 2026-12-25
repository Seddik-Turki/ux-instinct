from pathlib import Path
prev=Path('../research-47')
s=(prev/'build.py').read_text().replace('research-46','research-47').replace('2.13.6','2.13.7').replace('2.13.5','2.13.6').replace('2cd86691024dec6672c3f08e5966803ff1a0efd31cc182f511cafbda2071e950','9884432b034ac6f87008f5078e6841dd0da989de4c6119dee4bf6af2449c28d5')
s=s[:s.index('for folder in')]+"""for card in a:
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record. Under a shared lock reread and compare base revision. Merge disjoint edits or save a conflict copy. Keep other records and new typing on failure. Edit two tabs before autosave. Reopen both via UI. Preview without saving. Test zero idle writes.'
for folder in ('package','ux-instinct/scripts'):
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+chr(10),encoding='utf8',newline=chr(10))
 path=release/folder/'route.py'
 route_text=path.read_text(encoding='utf8')
 route_text=route_text.replace("documentation|transcript',text)",r"documentation|transcript(?! editor\\b)',text)")
 route_text=route_text.replace("PROSE=r'manuscripts?", "PROSE=r'thes(?:is|es)|dissertations?|books?|transcripts?|manuscripts?")
 route_text=route_text.replace(' nontext=scene or has(', " nontext=scene or has(r'cad|geometry|floor planner|furniture positions?|object placement',text) or has(")
"""+s[s.index(' path.write_text'):]
s=s.replace("with (release/'test_commands.py')","""p=release/'ux-instinct/SKILL.md'
p.write_text(p.read_text(encoding='utf8').replace("Verify its contents.","Read it, then reopen the original. Viewing a copy must leave the original unchanged. Require an explicit restore action to replace it."),encoding='utf8',newline=chr(10))
with (release/'ux-instinct/references/continuity.md').open('a',encoding='utf8') as f:
 f.write('''
### A preview is not a restore action

Change the same sentence differently in two tabs. Save in either order. Close both. Record which text the primary document opens with. Open the competing version from the app and inspect its text. Close without editing and open the primary document again. Verify that viewing history did not replace the primary text or create another version. Test restoring separately and offer a route back to the pre-restore state.
''')
with (release/'test_commands.py')""")
s=s.replace('class EditorScopes','class RecoveryInspection')
s=s.replace('def test_proposals(self):','def test_copy(self):\\n  _,body=route.select("Build an editor for essays with autosave.")\\n  self.assertIn("Preview without saving",body)\\n def test_proposals(self):')
s=s.replace('"Build an editor for essays with autosave."',"'Build an editor for essays with autosave.'").replace('"Preview without saving"',"'Preview without saving'")
Path('build.py').write_text(s)
Path('cases.json').write_bytes((prev/'external.json').read_bytes())

