from pathlib import Path
import sys,importlib.util,json
def load(n):
 spec=importlib.util.spec_from_file_location(f'r{n}',Path(f'../research-{n}/release/package/route.py'))
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
q=Path('../research-270/brief.txt').read_text().strip()
cases=[('spatial',q)]
for place in ['the museum gallery','a sculpture gallery','a gallery','a 15 by 8 metre gallery','the exhibition gallery','the art gallery']:
 for action in ['Drag exhibits across the floor of ','Drag fixtures inside ','Drag artwork around ']:
  cases.append(('spatial',f'Build a 3D exhibition planner. {action}{place}. Orbit the camera. Show an exhibit inventory with live coordinates.'))
for extra in ['Add a photo gallery.','Add a gallery of images.','A gallery of saved screenshots.','Include thumbnails for a reference gallery.','Add an image carousel.','Allow a lightbox.','Make a slideshow of photographs.','Show product photos.','Include a gallery of renders.','Add a gallery of saved views.','Add an image gallery panel.','Show a gallery of artwork previews.']:
 cases.append(('mixed',q+' '+extra))
for x in ['Make a product image gallery.','Create a 3D model gallery with photos.','Build a 3D museum gallery with a lightbox.','Make an online art gallery with filters.','Build a furniture gallery with an image carousel.','Create a 3D exhibition planner. Drag exhibits. Show a gallery of saved designs.','Make a gallery of museum exhibits.','Create a 3D gallery of sculptures with thumbnails.']:
 cases.append(('preserve',x))
for phrase in ['Drag artwork around a gallery of images.', 'Drag artwork around a gallery of saved views.', 'Do not drag artwork around the art gallery.', 'Drag artwork around a gallery to reorder thumbnails.', 'Drag artwork around the photo gallery.', 'Drag artwork around an image gallery.']:
 cases.append(('preserve','Create a 3D exhibition planner. '+phrase+' Show an exhibit inventory with live coordinates.'))
old=load(269)
new=load(274) if Path('release/package/route.py').exists() else old
rows=[]
for kind,x in cases:
 def analysis(m):
  h=m.guidance(x,True)
  return dict(ids=m.plan(x)[0],keys='Arrow keys nudge selection' in h,chars=len(h))
 a,b=analysis(old),analysis(new)
 ok=(b['keys'] and 'gallery' not in b['ids']) if kind=='spatial' else (a==b and old.guidance(x,True)==new.guidance(x,True))
 rows.append(dict(kind=kind,prompt=x,before=a,after=b,ok=ok))
for k in ['spatial','mixed','preserve']:
 g=[r for r in rows if r['kind']==k]
 print(k,len(g),sum(r['before']['keys'] for r in g),sum(r['ok'] for r in g))
 if new!=old:
  for r in g:
   if not r['ok']:print(r['prompt'][-117:],r['after'])
Path('routing.json').write_text(json.dumps(rows,indent=2))
print(rows[0]['before'],rows[0]['after'])
if new!=old:assert all(r['ok'] for r in rows)
