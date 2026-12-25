from pathlib import Path
src=Path('live.py').read_text(encoding='utf8').replace('range(4)','[2]').replace('   r=dict(name=name)',"""   if name!='show2-astra-control':continue
   r=dict(name=name)""").replace("'live.json'","'split.json'").replace('[:150]','[:500]').replace('4200','6500')
src=src.replace('exec(s)',"""s=s.replace(" def m():return fields(p,name)[1]", " def m():\\n  if p.locator('#chatTab').is_visible():p.locator('#chatTab').click()\\n  return fields(p,name)[1]").replace("  log=getloc", "  m()\\n  log=getloc")
exec(s)""")
exec(src)
