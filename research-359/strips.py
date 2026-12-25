from PIL import Image
from pathlib import Path
from collections import Counter
for root in (Path('../research-355/outputs'),Path('../research-356/outputs'),Path('outputs'),Path('../research-362')):
 affected=[]
 for f in root.glob('show*.jpg'):
  with Image.open(f) as im:
   w,h=im.size
   pix=im.resize((32,32)).convert('L')
   if sum(v<4 for v in pix.getdata())>100:affected.append(f.name)
 print(root,len(affected),affected[:8])
