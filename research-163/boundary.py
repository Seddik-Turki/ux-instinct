from pathlib import Path
s=Path('typecheck.py').read_text()
a=s.index(" for cmd in ")
b=s.index(" r['events']",a)
s=s[:a]+""" previous=new
 for _ in range(len(new)+1):
  p.keyboard.press('Control+z')
  p.wait_for_timeout(100)
  val=t().input_value()
  r['values'].append(val)
  if not val or val==previous:break
  previous=val
 r['expected']=previous
 r['steps']=len(r['values'])
 for cmd in ['Control+z','Control+Shift+z']:
  p.keyboard.press(cmd)
  p.wait_for_timeout(270)
  r['values'].append(t().input_value())
"""+s[b:]
s=s.replace("r['values']==['']*count+[new]", "r['values'][-3:]==['','',r['expected']] and not r['revived']")
s=s.replace("f.with_suffix('.cycle')","f.with_suffix('.boundary')")
s=s[:s.index(" for label,count")]+""" for label,count,old,new in [('edge',2,'Violet','Terracotta')]:
"""+s[s.index('   with application'):]
exec(s)

