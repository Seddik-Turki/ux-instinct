from comparison import *
name='show1-sol-prior.plain'
p=lab/'modifiers'/(name+'.json')
before=read(p)
other=lab/'new_capture'/p.name
after=read(other)
assert all(before[k]==after[k] for k in ['app','source','mode','events','point','errors'])
for k in modifier.stops:
 assert before[k]['page']==after[k]['page'] and before[k]['angles']==after[k]['angles']
archive=lab/'capture-artifacts'/'initial';archive.mkdir(parents=True,exist_ok=False)
for k in list(modifier.stops)+[None]:
 dest=p.with_suffix('.'+k+'.jpg') if k else p
 alt=other.parent/dest.name
 shutil.copy2(dest,archive/dest.name)
 shutil.copy2(alt,dest)
h=lab/'Revision.html';html=h.read_bytes()
shutil.copy2(h,archive/h.name)
for k in modifier.stops:
 fn=name+'.'+k+'.jpg'
 old,new=[base64.b64encode((d/fn).read_bytes()) for d in (archive,p.parent)]
 assert html.count(old)==1
 html=html.replace(old,new)
tmp=lab/'Revision.tmp'
tmp.write_bytes(html);tmp.replace(h)
print('Replaced one four-step trial with the matched recapture')
