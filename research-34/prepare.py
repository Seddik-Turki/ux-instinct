from pathlib import Path
s=Path('../research-32/build.py').read_text(encoding='utf8').replace("prev=root.parent/'research-31'","prev=root.parent/'research-33'").replace('v2.11.2.zip','v2.12.zip').replace('v2.11.1.zip','v2.11.2.zip').replace('33e3f6c5e81838276fd9e5814d3932a5d1991c02aacbd554e763eaa36b084fa9','3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d')
s=s[:s.index('for card in a:')]+r'''route=(release/'package/route.py').read_text(encoding='utf8')
anchor=" chat=r'chat|messag"
assert route.count(anchor)==1
route=route.replace(anchor,r""" if scene and requested(r'parts (?:tree|hierarchy)'):
  include('selectiontree')
 if requested(r'(?:reviewer|copy ?editor|translator|editorial) suggestions?') and has(r'translat(?:ions?|ors?)|bilingual|writing|manuscript|copy ?desk|document|editing|editable|editors?',text):
  include('reviewedits')
 if has(r'forms?|sign[- ]?up|applications? (?:process|wizard)|registration',text) and requested(r'saved (?:applications?|submissions? in progress)'):
  include('reentry')
"""+anchor)
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'route.py').write_text(route,encoding='utf8',newline='\n')
import examples
with (release/'test_contextual.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("\nclass Transfer(unittest.TestCase):\n def test_domain_pairs(self):\n  for q,want,avoid in "+repr(examples.cases)+":\n   with self.subTest(q=q):\n    ids=route.select(q)[0]\n    self.assertTrue(set(want)<=set(ids),ids)\n    self.assertFalse(set(avoid).intersection(ids),ids)\n")
'''+s[s.index('sys.path[:0]'):]
Path('build.py').write_text(s,encoding='utf8')
