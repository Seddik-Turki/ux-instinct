from pathlib import Path
src=Path('../research-507')
def copy(file,edits):
 s=(src/file).read_text(encoding='utf8').replace('507','510')
 for a,b in edits:
  assert a in s,a
  s=s.replace(a,b)
 Path(file).write_text(s,encoding='utf8')
copy('stage.html',[('<button data-w="1280">Desktop</button><button data-w="680">Split</button><button data-w="390">Phone</button>','<button data-w="1">Draft</button><button data-w="2">Short</button><button data-w="3">Wide</button><button data-w="4">Return</button>'),('Which design would you choose? Select an image to inspect it at full size.','Which layout keeps the conversation easy to read as space changes? Select an image to enlarge it.'),('#width510{display:flex;gap:4px}', '#width510{display:flex;gap:4px;flex-wrap:wrap}'),('Try live apps','Try live apps')])
copy('stage.js',[('innerWidth<740?390:1280','2'),("width510+'px'","(width510===3?680:390)+'px'")])
copy('ballot.py',[])
copy('verify.py',[('range(12)','range(8)'),('[390,680,1280]','[1,2,3,4]'),('if i<3:','if i<2:')])
s=(src/'build.py').read_text(encoding='utf8').replace('507','510')
s=s[:s.index('[(491,')]+s[s.index(',(497,'):].replace(',(497,','[(497,',1)
s=s.replace('enumerate([504,491,497])','enumerate([504,497])').replace('Visual design','Reading space')
a=s.index('   for w in [');b=s.index("   row['samples'][side]",a)
s=s[:a]+"""   n=row['id'].split('fold'+str(rnd)+'-')[1]+('-nudge' if side else '-control')
   p=Path('frames')/(str(rnd)+'-'+n+'.json')
   trace=json.loads(p.read_text())
   assert trace['source']==sha((d/'outputs'/(n+'.html')).read_bytes())
   for w,state in enumerate(['start','short','wide','return'],1):
    data=p.with_suffix('.'+state+'.jpg').read_bytes()
    assert sha(data)==trace[state]['image']
    samples['view.'+str(w)]=base64.b64encode(data).decode()
    proof.append([row['id'],side,w,sha(data)])
"""+s[b:]
s=s.replace("k.split('.')[1]+' × 860 px'","dict(zip(['view.1','view.2','view.3','view.4'],['Draft · 390 × 844','Short · 390 × 430','Wide · 680 × 360','Return · 390 × 844']))[k]")
s=s.replace("[(1280,'","[(1280,'").replace("[('Desktop',1280),('Split',680),('Phone',390)]","[('Draft',1),('Short',2),('Wide',3),('Return',4)]").replace('Opening layout','Draft layout').replace('Opening views','Draft views')
Path('build.py').write_text(s,encoding='utf8')

