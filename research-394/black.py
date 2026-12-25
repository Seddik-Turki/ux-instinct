from pathlib import Path
from PIL import Image
for d in ['layout','captures','recovery','drags','post-test']:
 for f in Path(d).glob('*.jpg'):
  im=Image.open(f).convert('L')
  if sum(im.histogram()[:4])>.01*im.width*im.height:print(str(f),round(sum(im.histogram()[:4])/(im.width*im.height),3))


