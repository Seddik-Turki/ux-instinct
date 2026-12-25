from pathlib import Path
def read(n,f):return (Path('..')/('research-'+str(n))/f).read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
for f in ['test.py','common.py','bench.py','scout.py','responsive.py','toolbar.js','toolbar.py']:
 s=read(284,f).replace('ember','poppy').replace('cobalt','iris').replace('sunbeam','honey')
 put(f,s)
put('frames.py','# Unmodified gallery guard.\n')
for f in ['component.py','visual_test.py','visual.html','visual.js','compare.py','ballot_test.py','report.py']:
 s=read(304,f).replace('research-284','research-307').replace('304','307').replace('Daybreak','Canopy').replace('pedestal','planter').replace('These are the same apps as round 284 with a new side assignment.', 'Four fresh pairs. Rate design before checking interaction.').replace("lab.parent/'research-307'","lab").replace("Path('../research-307')","Path.cwd()")
 if f=='component.py':
  s=s.replace('with sync_playwright() as pw:',"if __name__=='__main__':\n with_sync=True\nelse:with_sync=False\nif with_sync:\n with sync_playwright() as pw:").replace(' b=pw.chromium','  b=pw.chromium').replace(' for f in sorted(out.glob', '  for f in sorted(out.glob')
  start=s.index('  for w,h in sizes:')
  s=s[:start]+''.join(' '+line+'\n' for line in s[start:].splitlines())
  s=s.replace('   for w,h in sizes:',"   if not f.with_suffix('.1280').exists():continue\n   for w,h in sizes:").replace("s=r['mask']=c.evaluate(measure)","r['layout']=p.evaluate(check)\n      s=r['mask']=c.evaluate(measure)")
  s=s.replace('from test import *','from test import *\n'+read(303,'scout.py').split('from common import *')[1].split('def scout')[0])
 if f=='report.py':s=s.replace("connected=\"--connected\" in sys.argv","connected=True")
 put(f,s)
Path('connected').mkdir(exist_ok=True)
