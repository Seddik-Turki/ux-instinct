from probe import *
rows=[]
hint=subprocess.check_output([sys.executable,'-X','utf8','../research-93/release/package/route.py','inline'],input=prompt('rack1'),encoding='utf8').strip()
for n in [87,88]:
 base=here.parent/f'research-{n}'
 for name in sorted(read(base/'points.json')):
  meta=matches(base/'outputs'/(name+'.html'))
  arm=name.split('-')[-1]
  if arm=='revised':assert hint==meta['hint']
  for mode in ['blur','capture']:
   d=read(here/'outputs'/f'{name}.{mode}')
   assert 'issue' not in d and d['observed'] and d['preview'][0::2]==d['initial'][0::2],(name,d)
   rows.append(dict(app=name,arm=arm,mode=mode,model=meta['model'],sha256=meta['output'],clean=not d['errors'],**{k:d.get(k) for k in ['restore','canUndo','redo','retry','initial','committed','preview','interrupted','released','redoValue']}))
for arm in ['control','inline','revised']:
 for mode in ['blur','capture']:
  group=[r for r in rows if r['arm']==arm and r['mode']==mode]
  print(arm,mode,*[str(sum(r[k]==True for r in group))+'/'+str(sum(r[k]!=None for r in group)) for k in ['restore','redo','retry','clean']])
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
if Path('README.md').exists():
 with zipfile.ZipFile('Rackhouse-94.zip','w',zipfile.ZIP_DEFLATED) as z:
  for name in ['README.md','checks.csv','Review.html','Revision.html','probe.py','build.py','qa.py','capture_qa.py']:z.write(name)
  for f in Path('outputs').glob('*'):z.write(f)
  for name in ['brief.txt','proposed.txt']:z.write(root/name,name)
 with zipfile.ZipFile('Rackhouse-94.zip') as z:assert not z.testzip()
