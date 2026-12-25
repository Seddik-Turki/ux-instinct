from pathlib import Path
s=Path('live.py').read_text()
s=s[:s.index(" p.keyboard.down")] + """ for _ in range(3):p.keyboard.down('ArrowRight')
 held=coordinates(panel)
 bench=panel.locator('button:visible,[role=button]:visible').filter(has_text=re.compile('workbench',re.I)).first
 if not bench.count():bench=panel.get_by_text(re.compile('^workbench$',re.I)).first
 try:
  bench.click()
  for _ in range(2):p.keyboard.down('ArrowRight')
 finally:p.keyboard.up('ArrowRight')
 after=coordinates(panel)
 p.keyboard.press('ArrowRight')
 fresh=coordinates(panel)
 p.keyboard.press('Control+z')
 one=coordinates(panel)
 p.keyboard.press('Control+z')
 two=coordinates(panel)
 original=read(Path(name+'.json'))
 result=dict(app=name,width=w,before=before,held=held,after=after,fresh=fresh,undo1=one,undo2=two,right=isolated(before,held),stopped=held==after,undo=one==held and two==before,moved=[i for i in range(3) if fresh[i]!=after[i]]==[0])
 result['matches']=result['right'] and all(result[k]==original[v] for k,v in [('stopped','stopped'),('undo','history'),('moved','moved')])
""" + s[s.index(" result['scroll']"):s.index(" if result['right']")]+s[s.index(' assert p.evaluate'):]
exec(s.replace("Path('live'+","Path('handoffLive'+"))
