from PIL import Image,ImageDraw
from pathlib import Path
import sys
files=sorted(Path('outputs').glob('show*.390'))
files=[f for f in files if f.stem in ['show1-astra-nudge','show2-astra-control']]
modes=sys.argv[1:] or ['front0','right0','back0','left0','orbitrotated']
w,h=300,215
sheet=Image.new('RGB',(w*len(modes),h*len(files)),'white')
for i,f in enumerate(files):
 for j,k in enumerate(modes):
  img=f.with_suffix('.'+k+'.jpg')
  if not img.exists():continue
  a=Image.open(img)
  a.thumbnail((w,h-16))
  sheet.paste(a,(j*w,i*h+16))
  ImageDraw.Draw(sheet).text((j*w,i*h),f.stem+' '+k,fill='black')
sheet.save('contact.jpg',quality=90)

