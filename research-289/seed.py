from pathlib import Path
code=Path('probe.py').read_text(encoding='utf8')
code=code.replace('folder=lab/str(n)',"folder=lab/('seeds-'+str(n))").replace(" a.close()\n b.close()"," a.close()\n b.close()").replace(" z=start(tab,name)"," z=tab()\n r['pairs']=saved(z)\n z.wait_for_timeout(750)\n act(z,name,'home')")
code=code.replace("if n==280 and name.endswith('control')","if name.endswith('control')")
exec(code)
