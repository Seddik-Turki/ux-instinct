from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-350').resolve()))
from workflow import *
from responsive import responsive
from compare import app
orig=out/'show1-sol-nudge.html'
md=matches(orig)
assert get(orig)==get(Path('original.html'))
assert read(Path('direct.json'))['output']==sha(Path('direct.html').read_bytes())
rows=[dict(id='click353',label='Pinwheel · Send diagnostic',model=md['model'],apps=[app(Path(k+'.html')) for k in ['original','direct']],task='Type in chat. Click Send. Try another message with Enter. Compare the two paths on each side.')]
s=Path('../research-348/gallery.py').read_text(encoding='utf8')
s=s[s.index("s=get(root.parent/"):]
exec(s.replace('348','353').replace('two icon IDs renamed','a direct click handler').replace('ID repair on','Click repair on').replace('id_repair','click_repair'))
