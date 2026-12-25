from pathlib import Path
for k in ['verify.py','ballot.py','stage.html','stage.js','build.py']:
 s=(Path('../research-510')/k).read_text(encoding='utf8').replace('510','512')
 if k=='build.py':
  s=s[:s.index('[(497,')]+"""[(491,'Leafpress','Tab to a flap slider. Adjust it with the arrow keys and check whether you can see the result.')]:
"""+s[s.index(" d=Path("):]
  s=s.replace("'-nudge'","'-prior'").replace("d/'outputs'","Path('../research-488/outputs')")
  s=s[:s.index("   p=Path('frames')")]+"""   for w,(width,state) in enumerate([(width,state) for state in ('start','leftView') for width in (1280,390,320,680)],1):
    p=Path('frames')/f'{n}-{width}.json'
    trace=json.loads(p.read_text())
    assert not trace['errors']
    assert trace['source']==sha((Path('../research-488/outputs')/(n+'.html')).read_bytes())
    data=p.with_suffix('.'+state+'.jpg').read_bytes()
    assert sha(data)==trace[state]
"""+s[s.index("    samples['view."):]
  s=s[:s.index("   row['tests']")]+"""   row['tests'][side]={k:t for k,t in zip(samples,titles)}
  apps[rnd,i]=row
records=list(apps.values())
h=Path('../research-504/Review.html').read_text(encoding='utf8')
"""+s[s.index("s=h.split('const records="):]
  s="titles=[state+' · '+w for state in ['Opening','Arrow key'] for w in ['1280 × 860','390 × 844','320 × 640','680 × 360']]\n"+s
  s=s.replace("Reading space","Leafpress keyboard review").replace("Draft layout","Leafpress").replace("Draft views","Flap views").replace("[('Draft',1),('Short',2),('Wide',3),('Return',4)]","[(v,i+1) for i,v in enumerate(titles)]")
 if k=='stage.html':
  s=s.replace('Draft','Desktop').replace('Short','Phone').replace('Wide','Small').replace('Return','Landscape').replace('Which layout keeps the conversation easy to read as space changes?','Select an image to inspect it.').replace(' Select an image to enlarge it.','')
  s=s.replace('</button></div>\n<p id="caption512"','</button><button id="flipState" aria-pressed="false">After arrow key</button></div>\n<p id="caption512"')
 if k=='stage.js':
  s=s.replace('let width512=2','let width512=2').replace('(width512===3?680:390)',"([1280,390,320,680][(width512-1)%4])").replace("Number(b.dataset.w)===width512","b.id==='flipState'?width512>4:Number(b.dataset.w)===(width512-1)%4+1")
  s=s.replace("width512=Number(b.dataset.w);draw512()", "width512=b.id==='flipState'?(width512>4?width512-4:width512+4):Number(b.dataset.w)+(width512>4?4:0);draw512()")
 if k=='verify.py':
  s=s.replace('range(8)','range(4)').replace('for width in [1,2,3,4]:','for width in range(1,9):\n    if width==5:p.click("#flipState")').replace('data-w="{width}"','data-w="{(width-1)%4+1}"').replace("   p.click('#first button", "   p.click('#flipState')\n   p.click('#first button").replace('if i<2:', 'if i<4:')
 Path(k).write_text(s,encoding='utf8')

