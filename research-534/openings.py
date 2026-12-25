from scan import *
import base64
with browser() as b:
 for app,w,h,tw,th in [('wardrobe',1280,860,480,323),('screen',390,844,244,528),('wardrobe',390,844,244,528)]:
  fs=sorted((root/'frames').glob(f'{app}-*-{w}.jpg'))
  assert len(fs)==8
  cols=2 if w==1280 else 4
  for ix in range(0,8,2*cols):
   html=f'<style>body{{margin:0}}img{{width:{tw}px;height:{th}px;vertical-align:top}}</style>'
   for f in fs[ix:ix+2*cols]:
    assert read(f.with_suffix('.json'))['image']==sha(f.read_bytes())
    html+='<img src="data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode()+'">'
   p=b.new_page(viewport=dict(width=tw*cols,height=2*th),offline=True);p.set_content(html);p.screenshot(path=f'{app}{w}-{ix}.jpg',quality=94);p.close()
