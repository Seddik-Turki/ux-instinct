from PIL import Image
from pathlib import Path
for w in [1280,390]:
 paths=sorted(Path('survey').glob('*.'+str(w)+'.jpg'))
 thumb=(480,323) if w==1280 else (195,430)
 cols=2 if w==1280 else 4
 sheet=Image.new('RGB',(cols*thumb[0],((len(paths)+cols-1)//cols)*thumb[1]))
 for i,p in enumerate(paths):
  sheet.paste(Image.open(p).resize(thumb),((i%cols)*thumb[0],i//cols*thumb[1]))
 sheet.save('overview'+str(w)+'.jpg',quality=88)
