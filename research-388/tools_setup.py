from pathlib import Path
for num in ['388','390']:
 dst=Path('../research-'+num)
 for f in ['allFull.py','live_tab.py','steps.py','ballot_test.py']:
  s=(Path('../research-386')/f).read_text().replace('386',num).replace('from keys','from probe').replace('held.texts','held.reload')
  (dst/f).write_text(s)
 if num=='390':
  for f in ['probe.py','results.py','gallery_build.py']:
   (dst/f).write_bytes(Path(f).read_bytes())
