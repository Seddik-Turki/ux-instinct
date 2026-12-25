from PIL import Image,ImageChops
import math,io
def signed(d):return (d+180)%360-180
def heading(x,y):return math.degrees(math.atan2(y,x))
def stroke(pivot,grip,deg):
 x,y=pivot;u,v=grip[0]-x,grip[1]-y
 t=math.radians(deg)
 return (round(x+u*math.cos(t)-v*math.sin(t)),round(y+v*math.cos(t)+u*math.sin(t)))
def measure(im,bounds,pivot=None):
 left,top,right,bottom=bounds
 im=im.convert('RGB').crop(bounds)
 r,g,b=im.split()
 def gt(c,x):return c.point([0 if j<x else 255 for j in range(256)])
 mask=ImageChops.darker(gt(ImageChops.subtract(b,r),54),gt(ImageChops.subtract(b,g),30))
 mask=ImageChops.darker(mask,gt(b,90))
 w,h=im.size
 pixels=bytearray(mask.tobytes());main=[];i=0
 while True:
  i=pixels.find(b'\xff',i)
  if i<0:break
  group=[i];pixels[i]=0
  for v in group:
   for k in [v+1,v-1,v+w,v-w]:
    if 0<=k<w*h and pixels[k] and abs(k%w-v%w)<=1:
     group.append(k);pixels[k]=0
  if len(group)>len(main):main=group
 if len(main)<40:return None
 pts=[(left+v%w,top+v//w) for v in main]
 n=len(pts)
 x=sum(u for u,v in pts)/n;y=sum(v for u,v in pts)/n
 xx=sum((u-x)**2 for u,v in pts)/n
 yy=sum((v-y)**2 for u,v in pts)/n
 xy=sum((u-x)*(v-y) for u,v in pts)/n
 a=math.atan2(2*xy,xx-yy)/2
 c,s=math.cos(a),math.sin(a)
 ratio=math.hypot(xx-yy,2*xy)/(xx+yy)
 if not pivot:pivot=[(left+right)/2,(top+bottom)/2]
 dx,dy=x-pivot[0],y-pivot[1]
 if dx*c+dy*s<0:c=-c;s=-s
 grip=min(pts,key=lambda pair:(pair[0]-x-.24*dx)**2+(pair[1]-y-.24*dy)**2)
 return dict(count=n,center=[round(x,2),round(y,2)],grip=grip,axis=round(heading(c,s),2),bearing=round(heading(dx,dy),2),offset=round(abs(dx*s-dy*c),2),radius=round(math.hypot(dx,dy),2),linearity=round(ratio,3))
if __name__=='__main__':
 from PIL import ImageDraw
 for t in range(-180,181,4):
  img=Image.new('RGB',(460,330),'#ffffff');d=ImageDraw.Draw(img)
  p=(224,167)
  d.line((stroke(p,(237,167),t),stroke(p,(354,167),t)),fill='#1848ed',width=10)
  m=measure(img,(15,9,452,320),p)
  assert abs(signed(m['axis']-t))<1 and m['offset']<1.5,(m,t)
 print('91 rotated shapes passed')
