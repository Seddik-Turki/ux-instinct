from pathlib import Path
old=Path('../research-156/build.py').read_text()
code=old[:old.index("patch('read|")].replace('research-154','research-156')+r'''
anchor=" if has(r'static (?:infographic"
patch(anchor,""" if has(r'museums?|exhibits?|exhibitions?|curators?|artifacts?|artworks?',text):
  text=re.sub(r'\\bgallery (?=location|address|number|wing|floor|room)','museum ',text)

"""+anchor)
patch(" topics=set(ids)\n if 'feed' in topics", """ topics=set(ids)
 if {'outcome','outbox'}<=topics and has(r'outbox',msg.lower()) and not has(r'email|newsletter|undo send|scheduled send|publish(?:ing)?|file transfers?|uploads?|imports?|exports?',msg.lower()):
  topics.remove('outcome')
 if 'feed' in topics""")
anchor=" # Artwork requested inside an interactive product should not silence editor checks."
patch(anchor,anchor+"""
 text=re.sub(r'\\billustration of (?:each|its|the|a|an) (?:[\\w-]+ ){0,2}(?:sculpture|specimen|artifact|artwork|object|exhibit|product|plant|item)\\b','artwork',text)""")
anchor=" return stage+'Then, before finishing, apply this when relevant. '+cue+"
patch(anchor,""" if 'outcome' in ids and 'outbox' in ids:
  cue=cue.replace('Keep controls and totals clear at short heights.', 'Keep controls clear at short heights.')
  if 'native number inputs' in cue:cue=cue.replace('Switch mid-draft and return. ','')
  cue+='Show queued/sent/failed and Retry per item. '
"""+anchor)
'''+old[old.index("for n in ['package/route.py'"):].replace('2.17.30','2.17.31').replace('2.17.29','2.17.30')
Path('build.py').write_text(code)
p=Path('coverage.py')
p.write_text(p.read_text().replace('[154,156]','[156,159]'))



