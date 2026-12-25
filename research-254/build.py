from pathlib import Path
s=Path('../research-253/exercise.py').read_text()
s="""from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-253'))
"""+s
s=s.replace('path=out/','path=lab/').replace("dest=f.with_suffix('.'+mode)","dest=lab/(f.stem+'.'+mode)")
s=s.replace("modes=['canvas','list','name','fixed','narrow']","modes=['steady','shift','fixed','narrow']")
s=s.replace("if not f.with_suffix('.1280').exists()", "if not f.with_suffix('.narrow').exists()")
s=s.replace("  if mode=='narrow':p.set_viewport_size(dict(width=1040,height=860))","""  canvas=p.locator('canvas:visible').first
  r['beforeBox']=canvas.bounding_box()
  if mode in ['shift','narrow']:
   p.add_style_tag(content='body{translate:0 52px!important;transition:none!important}html{background:#e6e9e6!important}')
  r['afterBox']=canvas.bounding_box()""")
s=s.replace("  p.mouse.move(x+47,y+21)","  if mode in ['fixed','narrow']:p.mouse.move(x+47,y+21)")
s=s.replace("  r['picked']=change(r['start'],r['preview'],1)","""  if mode in ['steady','shift']:
   r['trusted']=any(e[0]=='pointerup' and e[1] and abs(e[4]-x-45)<1 and abs(e[5]-y-21)<1 for e in r['events'])
  r['picked']=change(r['start'],r['preview'],1)""")
Path('shift.py').write_text(s)
