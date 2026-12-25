from pathlib import Path
src=Path('../research-297')
for f in src.iterdir():
 if f.suffix not in {'.html','.js','.py'} or f.name in {'Review.html','study.py','host.py','reuse.py','opposite.py','summary.py','reverse_lab.py','folio_preview.py'}:continue
 assert not Path(f.name).exists()
 s=f.read_text(encoding='utf8').replace('297','303')
 if f.name=='preview.py':s=s[:s.index(' if f.stem')]+s[s.index(' s=render'):]
 if f.name=='frames.py':s=s[:s.index(' allowed=')]+' allowed=[]\n'+s[s.index(' for i,tag'):]
 if f.name in ['scout.py','watch.py']:s=s.replace('show*-nudge','show*').replace('len(ready)==4','len(ready)==8')
 if f.name in ['compare.py','lab.html','lab.js','replay.js','replay.html','results.py']:
  for a,b in [('One app in each pair appeared in the earlier Folio round. ',''),('Folio follow-up','Kiln'),('Folio','Kiln'),('the back cover of The Blue Gate','the description for Juniper'),('The Blue Gate','Juniper'),('Winter Roses','Blue Dune'),('cover copy','description'),('Cover copy','Description'),('Check the cover,','Check the description,'),('book','collection'),('Save that version without typing.','Save without typing. Reopen, switch back and repeat.')]:s=s.replace(a,b)
 Path(f.name).write_text(s,encoding='utf8')
Path('selectors.json').write_text('{}')
