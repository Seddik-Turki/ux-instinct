from pathlib import Path
from PIL import Image,ImageDraw
import sys
names=sorted(Path('outputs').glob('*.390.jpg'))
if len(sys.argv)>1:names=[n for n in names if sys.argv[1] in n.name]
out=Image.new('RGB',(275*len(names),612),'white')
for j,n in enumerate(names):
 im=Image.open(n)
 im.thumbnail((270,590))
 out.paste(im,(275*j,19))
 ImageDraw.Draw(out).text((275*j,2),n.name.split('.')[0],fill='black')
out.save('mobile.jpg',quality=91)
