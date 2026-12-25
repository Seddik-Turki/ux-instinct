import zipfile, pathlib
p=pathlib.Path
with zipfile.ZipFile('UX-Instinct-86.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in ['README.md','Review.html','UX-Instinct-v2.17.0-preview.zip','coverage.json','qa.log','unit.log','install.log','qa.py']:z.write(f)
 for i,name in [(83,'Quire'),(84,'Signal Room'),(85,'Arcade')]:
  for f in ('checks.csv','brief.txt','context.txt'):z.write(f'../research-{i}/{f}',f'evidence/{name}/{f}')
with zipfile.ZipFile('UX-Instinct-86.zip') as z:assert z.testzip() is None
