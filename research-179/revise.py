from pathlib import Path
for f in ['coverage','generalize','sort_matrix']:
 p=Path(f+'.py')
 p.write_text(p.read_text().replace('[172,174]','[174,179]'))
p=Path('build.py')
s=p.read_text().replace('research-172','research-174').replace('2.17.35','2.17.36').replace('2.17.34','2.17.35')
s=s[:s.index("patch('def field_guidance")]+"""pos=src.index(' for m in re.finditer',src.index('def object_rows('))
src=src[:pos]+Path('selectors.txt').read_text()+src[pos:]
patch('shopping|price|guest|task|ticket|waiting|paint|color|colour|play|music','shopping|price|guest|task|to-do|todo|ticket|waiting|paint|color|colour|play|music')
patch('sales|revenue|paint|colors?', 'saved camera|room presets?|rendering options?|visiting guests?|sales|revenue|paint|colors?')
patch(" return deferred(msg,script)",Path('fallback.txt').read_text()+" return deferred(msg,script)")
data['test_scene_rows.py']=Path('new_tests.txt').read_bytes()
"""+s[s.index("for n in ['package/route.py'"):]
p.write_text(s)
