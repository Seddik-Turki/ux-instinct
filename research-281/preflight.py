from pathlib import Path
import sys
lab=Path.cwd()
n=int(sys.argv[1])
src=lab.parent/f'research-{n}'
sys.path.insert(0,str(src))
from workflow import *
code=get(src/'compare.py').replace('for i in [1,2]:','for i in [1]:').replace("Path('Review.html')","Path('preview.html')")
exec(code)
code=get(src/'live.py').replace('range(4)','range(2)').replace("p.goto('http://127.0.0.1:48731/'+ver+'/Review')","p.goto('http://127.0.0.1:48731/')").replace('  for i in range(2):',"""  p.set_content(Path('preview.html').read_text(encoding='utf8'))
  for i in range(2):""").replace("if len(sys.argv)>1 and sys.argv[1] not in name:continue","").replace("'spot.json'","'preflight'+str(n)+'.json'").replace('[1280,390]','[390]')
exec(code)
