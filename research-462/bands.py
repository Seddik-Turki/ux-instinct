from PIL import Image
from pathlib import Path
import sys
for path in Path('.').glob('*/*.jpg'):
 if sys.argv[1:] and not any(s in path.name for s in sys.argv[1:]):continue
 img=Image.open(path).convert('L')
 w,h=img.size
 y=img.resize((1,h),Image.Resampling.BOX)
 rows=[j for j in range(h) if y.getpixel((0,j))<3]
 if len(rows)>30:print(path,len(rows),min(rows),max(rows))
