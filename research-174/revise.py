from pathlib import Path
for f in ['coverage','generalize','sort_matrix']:
 p=Path(f+'.py')
 p.write_text(p.read_text().replace('[168,172]','[172,174]'))
p=Path('build.py')
s=p.read_text().replace('research-168','research-172').replace('2.17.34','2.17.35').replace('2.17.33','2.17.34')
s=s[:s.index("patch('copy|")]+'''patch('def field_guidance(msg,ids,stage):',Path('order.txt').read_text()+'\\ndef field_guidance(msg,ids,stage):')
patch(" if 'sortable' in ids:", """ if 'sortable' in ids or (prose_list(text) and manual_sequence(text)):
  cue=cue.replace('Keep controls clear at short heights.', 'Keep controls clear.').replace('Reconnect twice and check the transcript.', 'Check delivery after two reconnects.')""")
patch('Offer keyboard moves via Alt+Up/Down on handles. Preserve IDs, drafts and focus.', 'Use Alt+Up/Down for keyboard moves on handles. Keep IDs, drafts and focus.')
data['test_manual_order.py']=Path('new_tests.txt').read_bytes()
'''+s[s.index("for n in ['package/route.py'"):]
p.write_text(s)
