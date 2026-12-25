from pathlib import Path
s=Path('focus.py').read_text()
s=s.replace("['tab','frame']","['frame','key']")
s=s.replace(" move(p,x,y,-38,15)",""" if mode=='key':
  name_button(p).click()
  for _ in range(3):p.keyboard.down('ArrowRight')
 else:move(p,x,y,-38,15)""")
s=s.replace(" p.mouse.move(x-70,y+28,steps=6)",""" if mode=='key':
  name_button(p).click()
  for _ in range(2):p.keyboard.down('ArrowRight')
 else:p.mouse.move(x-70,y+28,steps=6)""")
s=s.replace(" p.mouse.up()"," if mode=='key':p.keyboard.up('ArrowRight')\n else:p.mouse.up()")
s=s.replace(" r['cancelled']="," r['stable']=all(r[k]==c for k in ['away','back','moved','released'])\n r['cancelled']=")
exec(s)
