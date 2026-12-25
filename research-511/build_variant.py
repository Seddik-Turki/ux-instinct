from pathlib import Path
src=Path('../research-510')
for k in ['verify.py','ballot.py','stage.html','stage.js','build.py']:
 s=(src/k).read_text(encoding='utf8').replace('510','511')
 if k=='verify.py':s=s.replace('range(8)','range(2)')
 if k=='build.py':
  s='from patches import one,two\n'+s
  s=s[:s.index('[(497,')]+"""[(504,'Towpath','Resize the live view after writing several lines. Compare the draft, conversation and Send action.')]:\n"""+s[s.index(' d=Path('):]
  s=s.replace('for i,row in enumerate(rows):',"""for i,row in enumerate(x for x in rows if x['model'].endswith('sol')):
  original=row['apps'][1]
  css=one if 'show1-' in row['id'] else two
  assert '</style>' in original
  row['apps']=[original,original.replace('</style>',css+'</style>',1)]""")
  s=s.replace("('-nudge' if side else '-control')","'-nudge'").replace("p=Path('frames')/","p=Path('frames' if side else '../research-510/frames')/").replace("(d/'outputs'/(n+'.html'))","((Path('frames') if side else d/'outputs')/(n+'.html'))")
  s=s[:s.index('records=[')]+"""records=list(apps.values())\n"""+s[s.index("s=h.split('const records="):]
  s=s.replace("s=h.split('const records=", "s=h.split('const records=",1)
  s=s.replace("assert 'function loadLive()'", """s=s.replace('Skill on ','Layout change on ').replace('Reading space','Short-screen layouts')
assert 'function loadLive()'""")
 Path(k).write_text(s,encoding='utf8')

