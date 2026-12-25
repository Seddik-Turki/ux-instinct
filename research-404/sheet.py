from PIL import Image
from pathlib import Path
files=sorted(Path('checks').glob('*.orbit.json'))
view=Image.new('RGB',(990,len(files)*222),'white')
for i,f in enumerate(files):
 for j,k in enumerate(['side','turned','back']):
  im=Image.open(f.with_suffix('.'+k+'.jpg'));view.paste(im.resize((330,222)),(j*330,i*222))
 print(i,f.name)
view.save('orbit.jpg',quality=89)
