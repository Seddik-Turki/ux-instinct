from pathlib import Path
for f in ['coverage','generalize','sort_matrix']:
 p=Path(f+'.py')
 p.write_text(p.read_text().replace('[174,179]','[179,180]'))
p=Path('build.py')
s=p.read_text().replace('research-174','research-179').replace('2.17.36','2.17.37').replace('2.17.35','2.17.36')
s=s[:s.index("pos=src.index")]+"""patch('def object_rows(msg):',Path('recovery.txt').read_text()+'\\ndef object_rows(msg):')
patch("  if m[0]=='table' and re.search",r'''  if re.match(r' (?:of |for )?(?:[\\w-]+ ){0,2}presets?\\b',after):continue
  if m[0]=='table' and re.search''')
patch("  objects=r'(?:cabinets?", "  objects=r'(?:set pieces?|tents?|(?:exhibit )?displays?(?= by dragging)|cabinets?")
patch("names=r'(?:objects?|props?|pieces?", "names=r'(?:objects?|props?|tents?|pieces?")
patch("if match[0].startswith(('scene ','object '))", "if match[0].startswith(('scene ','object ')) or (match[0]=='outliner' and has(names,before))")
patch(' ids,body=render([h[3] for h in hits],scene,indexed,detail)', ''' if scene and object_rows(text) and {'selectiontree','manipulation','media'}<={h[3] for h in hits}:
  hits.sort(key=lambda h:h[3]=='media')
 ids,body=render([h[3] for h in hits],scene,indexed,detail)''')
patch("    if object_rows(msg):", "    cue+=local_layout_recovery(msg)\\n    if object_rows(msg):")
patch("Leave text inputs alone.'", "Leave text inputs alone.'+local_layout_recovery(msg)")
data['test_layout_recovery.py']=Path('new_tests.txt').read_bytes()
"""+s[s.index("for n in ['package/route.py'"):]
p.write_text(s)
