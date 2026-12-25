from pathlib import Path
src=Path('live.py').read_text(encoding='utf8').replace('range(4)','[2]').replace('   r=dict(name=name)',"""   if name!='show2-astra-control':continue
   page.click('#solo'+side)
   r=dict(name=name)""").replace("'live.json'","'retest.json'").replace('[:150]','[:500]').replace('4200','6800')
exec(src)
