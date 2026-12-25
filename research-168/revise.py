from pathlib import Path
for f in ['coverage','generalize']:
 p=Path(f+'.py')
 p.write_text(p.read_text().replace('[159,160]','[160,168]'))
p=Path('build.py')
s=p.read_text().replace('research-159','research-160').replace('2.17.32','2.17.33').replace('2.17.31','2.17.32')
s=s[:s.index('a=src.index(')]+'''patch('stage directions|subtitles?', 'stage directions|(?:presenter|voiceover|voice-over|broadcast|radio|podcast|narration|screen|shooting|dialogue|host) scripts?|screenplays?|subtitles?')
patch(" if not topics&{'outbox','chat'} or topics-", """ if 'sortable' in topics and prose_list(' '.join(msg.lower().split())):topics.discard('sortable')
 if not topics&{'outbox','chat'} or topics-""")
patch(" return stage+'Then, before finishing, apply this when relevant. '+cue+", """ if 'sortable' in ids:
  cue=cue.replace('Switch mid-draft and return. ','').replace('Keep controls and totals clear at short heights.','Keep controls clear.')
  cue+='Offer keyboard moves. Reorder by ID. Keep drafts and focus. '
 return stage+'Then, before finishing, apply this when relevant. '+cue+""")
data['test_sortable_prose.py']=Path('new_tests.txt').read_bytes()
'''+s[s.index("for n in ['package/route.py'"):]
p.write_text(s)
