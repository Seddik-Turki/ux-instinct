from pathlib import Path
import json,shutil
src=Path('../research-193')
assert len(list(Path('outputs').glob('*.html')))==4 or Path('joined.json').exists()
def read(p):return json.loads(p.read_text())
assert read(Path('freeze.json'))['prompts']==read((src/'freeze.json'))['prompts']
adapters=read(Path('selectors.json'))
c=read(src/'selectors.json')
for n,d in c.items():
 target=n.replace('nudge','prior')
 adapters[target]=d
 for p in [*src.glob(n+'.*'),*(src/'outputs').glob(n+'.*')]:
  if p.suffix in ['.attempt','.initial']:continue
  dest=Path(str(p.relative_to(src)).replace(n,target))
  if dest.exists():assert dest.read_bytes()==p.read_bytes()
  else:shutil.copyfile(p,dest)
Path('selectors.json').write_text(json.dumps(adapters,indent=2))
for n in ['panelcheck.py','ballot_test.py','check_sequence.py','compare.py','samples.py','replay.html','replay.js','report.py']:
 s=(src/n).read_text(encoding='utf8')
 if n in ['compare.py','check_sequence.py','panelcheck.py','ballot_test.py']:
  s=s.replace('193','195').replace("['Review']","['Review','Revision']").replace("('Review','control')","('Review','control'),('Revision','prior')").replace('research-186','research-193').replace('2.17.39 on','2.17.40 on').replace('==1200','==2400')
 if n=='panelcheck.py':
  s=s.replace("  getloc(fr,key,name).click()", """  if name=='show1-astra-nudge' and fr.locator('#picker').is_visible():
   fr.locator('#picker').select_option(index=int(key=='other'))
   p.wait_for_timeout(310)
   fr.locator('button[data-pane=chat]').click()
  else:getloc(fr,key,name).click()""")
 if n=='compare.py':
  s=s.replace('Focus can differ here.', 'Focus and timing can differ here. One preview uses messaging between frames to keep the sandbox intact.')
 Path(n).write_text(s,encoding='utf8')
Path('joined.json').write_text(json.dumps(list(c)))
