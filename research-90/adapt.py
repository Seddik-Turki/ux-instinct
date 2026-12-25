from pathlib import Path
p=Path('common.py')
s=p.read_text().replace(' meta=read(f.with_suffix',""" if arm=='recovery':f=out/f'{app}-{m}-recovery.html'
 meta=read(f.with_suffix""")
pass
s=Path('overlap.py').read_text()
s=s[:s.index('  for mode in')]+"""  import time
  for m in ['astra','sol']:
   deadline=time.monotonic()+410
   while not (out/f'folio-{m}-recovery.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(2)
   for mode in ['confirm','cancel']:
    for app in ['folio']:
     for arm in ['recovery']:
"""+s[s.index('      f,meta=source'):]
Path('extra_run.py').write_text(s)
s=Path('../research-89/new_tabs.py').read_text()
s=s[:s.index("  for m in")]+s[s.index("  for m in"):].replace("['sol','astra']","['astra','sol']").replace('revised','recovery')
s=s.replace("if arm=='revised'","if arm=='recovery'")
Path('regress.py').write_text(s)

