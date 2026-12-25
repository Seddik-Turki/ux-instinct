from pathlib import Path
def edit(k,*pairs):
 p=Path(k)
 s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
edit('rotate.py',('top|above|plan|overhead|bird','end|axial|side|along|section|profile'),("p.locator('canvas:visible').first.bounding_box()","p.locator(cfg.get(n,{}).get('surface','canvas:visible')).first.bounding_box()"),("document.elementFromPoint(x,y)?.tagName===\"CANVAS\"","!!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')"))
edit('rotate.py',("""p.evaluate('([x,y])=>!!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')',grip)""","""p.evaluate("([x,y])=>!!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')",grip)"""))
edit('arrows.py',("""p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName==="CANVAS"',grip)""","""p.evaluate("([x,y])=>!!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')",grip)"""))
edit('oblique.py',("document.elementFromPoint(x,y)?.tagName==='CANVAS'","!!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')"),("x,y=c.get('obliqueGrip',a['blue']['grip'])","""x,y=c.get('obliqueGrip',a['blue']['grip'])
 if 'obliqueGrip' not in c:
  blue=a['blue']
  angle=math.radians(blue['axis'])
  radius=min(45,max(12,math.sqrt(blue['count'])*.65))
  x=round(blue['center'][0]+radius*math.cos(angle))
  y=round(blue['center'][1]+radius*math.sin(angle))"""))

