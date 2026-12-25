from pathlib import Path
from PIL import Image,ImageChops,ImageStat
for f in sorted(Path('frames').glob('*.jpg')):
 if '-680.' in f.name:continue
 original=Path('../research-512/frames')/f.name
 d=ImageChops.difference(Image.open(f),Image.open(original))
 if d.getbbox():print(f.name,d.getbbox(),round(max(ImageStat.Stat(d).mean),3),sum(d.convert('L').histogram()[20:]))
