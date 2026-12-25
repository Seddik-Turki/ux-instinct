from rotate import *
from math import radians,sin,cos
def suggest(f):
 d=read(f.with_suffix('.scout'))
 print(f.stem,d.get('issue'))
 if 'top' not in d:return
 m=d['top']
 print(m['bounds'],m['degrees'][:9],m['inputs'][:8])
 v=m['blue']
 print(v)
 if not v:return
 im=Image.open(out/(f.stem+'.scout.top.jpg')).convert('RGB')
 x,y=v['center'];t=radians(v['axis'])
 picks=[]
 for i in range(-180,181):
  a,b=round(x+i*cos(t)),round(y+i*sin(t))
  if not(0<=a<im.width and 0<=b<im.height):continue
  r,g,z=im.getpixel((a,b))
  if z>80 and z-r>42 and z-g>21:picks.append((i,a,b))
 if not picks:return
 print('span',picks[0],picks[-1],'grips',picks[round(len(picks)*.18)],picks[round(len(picks)*.82)])
for f in out.glob('*.html'):
 if f.with_suffix('.scout').exists() and (not sys.argv[1:] or f.stem in sys.argv[1:]):suggest(f)
