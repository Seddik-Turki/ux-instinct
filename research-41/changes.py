from pathlib import Path
p=Path('build.py')
s=Path('../research-39/build.py').read_text()
s=s[:s.index('cards=json.loads')]+'''for folder in ('package','ux-instinct/scripts'):
 path=release/folder/'route.py'
 route_text=path.read_text(encoding='utf8')
 more=(root/'context.txt').read_text(encoding='utf8')
 route_text=route_text.replace("def plan(prompt,entries=None):",more+chr(10)+"def plan(prompt,entries=None):").replace("static (?:page|site|brand|content|landing)","static (?:page|site|brand|content|landing|ad|advertisement|poster|mockup)")
 path.write_text(route_text,encoding='utf8',newline='\\n')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write("\\nclass LanguageCoverage(unittest.TestCase):\\n def test_alternate_phrasing(self):\\n  for expected,q in "+repr(json.loads((root/'cases.json').read_text()))+":\\n   ids,t=route.select(q)\\n   self.assertEqual(expected.lstrip('!') in ids,not expected.startswith('!'),q)\\n   self.assertLessEqual(len(t),1450)\\n")
'''+s[s.index('sys.path[:0]'):]
s=s.replace('research-38','research-39').replace('2.13.0','2.13.1').replace('2.12.2','2.13.0').replace('201e7d9d07f24e64cc9bc01dcc934069bc861ecce3f98bda33ca4c8d8d1b0449','32d5bdc32df0fc14e02a0309b2d159fb15ac3db4bc0fb17281a1c0d78eaa7518')
p.write_text(s)
