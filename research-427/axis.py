from pathlib import Path
p=Path('fine.py');s=p.read_text(encoding='utf8')
s=s.replace('def trial(b,n,side):',"def trial(b,n,side,vertical=False,shift=True):").replace("m='fine'+side","m=('fine' if shift else 'coarse')+('up' if vertical else '')+side")
s=s.replace("  p.keyboard.down('Shift');p.mouse.down()","  if shift:p.keyboard.down('Shift')\n  p.mouse.down()\n  move=lambda j:p.mouse.move(x if vertical else x+j,y-j if vertical else y)")
s=s.replace("p.mouse.move(x+d*j,y)","move(d*j)").replace("p.mouse.move(x+20,y,steps=5);","move(20);").replace("p.mouse.move(x+23,y);","move(23);")
s=s.replace("for side in ['left','right']:trial(b,n,side)","for side in ['left','right']:\n    for vertical,shift in [(False,True),(True,True),(False,False),(True,False)]:trial(b,n,side,vertical,shift)").replace('print(n,side,','print(n,m,')
p.write_text(s,encoding='utf8')
p=Path('gallery_build.py');s=p.read_text(encoding='utf8').replace('def smokePath(f):',"""for side,label in [('left','First'),('right','Second')]:
 allm['fineup'+side]=fineKeys
 sections.append((label+' flap · Vertical Shift-drag',['Initial pose','Up 40 px','Back to start','Down 40 px','Back to start','Up 20 px then Escape','Move again and release']))
def smokePath(f):""")
s=s.replace('horizontal Shift-drag','Shift-drag').replace("caption=f\"Nearby targets","caption=('Vertical · ' if 'up' in m else 'Horizontal · ')+f\"Nearby targets")
p.write_text(s,encoding='utf8')
p=Path('audit.py');s=p.read_text().replace("'fineleft','fineright'","'fineleft','fineright','fineupleft','fineupright'");p.write_text(s)

