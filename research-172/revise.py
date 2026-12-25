from pathlib import Path
for f in ['coverage','generalize','sort_matrix']:
 p=Path(f+'.py')
 p.write_text(p.read_text().replace('[160,168]','[168,172]'))
p=Path('build.py')
s=p.read_text().replace('research-160','research-168').replace('2.17.33','2.17.34').replace('2.17.32','2.17.33')
s=s[:s.index("patch('stage directions")]+r'''patch('copy|findings|runbooks?', 'copy|findings|observations?|meeting minutes|liner notes|(?:object|exhibit|artifact) captions?|runbooks?')
patch(" if not intent(text):return [],'',False,[]", """ if prose_list(text):
  text=re.sub(r'\\b(?:and |then )?message (?:the|their|a|an|our|my) (?:curator|supervisor|chair|manager|producer|coordinator|reviewer)\\b','and chat with a colleague',text)
  text=re.sub(r'\\breorders (?=(?:the )?(?:agenda items|scenes|segments|panels|tracks|chapters|slides)\\b)','reorder ',text)
 if not intent(text):return [],'',False,[]""")
patch(" if 'sortable' in topics and prose_list", """ if 'gallery' in topics and has(r'gallery manager',msg.lower()) and has(r'(?:object|exhibit|artifact) captions?',msg.lower()) and not has(r'thumbnails?|lightbox|images?|photos?|slideshow|albums?',msg.lower()):topics.discard('gallery')
 if 'sortable' in topics and prose_list""")
data['test_workspace_prose.py']=Path('new_tests.txt').read_bytes()
'''+s[s.index("for n in ['package/route.py'"):]
p.write_text(s)
