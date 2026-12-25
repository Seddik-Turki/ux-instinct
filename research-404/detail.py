from PIL import Image
import sys
names=sys.argv[1:]
im=Image.new('RGB',(580,len(names)*400))
for i,n in enumerate(names):
 a=Image.open('checks/'+n+'.oblique.aim.jpg')
 im.paste(a.crop((180,150,760,550)),(0,i*400))
im.save('targets.jpg',quality=92)
