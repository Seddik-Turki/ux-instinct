from pathlib import Path
s=Path('test_tabs.py').read_text()
s=s.replace("meta=read(f.with_suffix('.json'))","if arm=='revised':f=out/f'{app}-{m}-revised.html'\n meta=read(f.with_suffix('.json'))")
s=s.replace(" b.close()\n if mode!='serial':a.close()"," if mode=='reverse':a.close()\n b.close()\n if mode not in ['serial','reverse']:a.close()")
s=s[:s.index("  for mode in")]+"""  import time
  for m in ['sol','astra']:
   deadline=time.monotonic()+380
   while not (out/f'folio-{m}-revised.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   for mode in ['normal','reverse','serial','freeze']:
    for app in ['folio']:
     for arm in ['revised']:
"""+s[s.index('      f,meta=source'):]
Path('new_tabs.py').write_text(s)
