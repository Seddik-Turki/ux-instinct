from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-355').resolve()))
from compare import *
orig=out/'show2-astra-nudge.html'
md=matches(orig)
assert get(orig)==get(Path('raw.html'))
assert get(Path('guard.html'))==get(orig).replace('    const previous=scroller.scrollTop;','    if(!scroller.clientHeight)return;'+chr(10)+'    const previous=scroller.scrollTop;')
apps=[];samples=[];tests=[]
for tag in ['raw','guard']:
 f=Path(tag+'.html')
 v=read(f.with_suffix('.json'))
 assert v['output']==sha(f.read_bytes()) and not v['errors']
 apps.append(app(f))
 samples.append({});tests.append({})
 for k in ['lineBefore','lineReturn','lineFocus']:
  samples[-1][k]=base64.b64encode(Path(tag+'.'+k+'.jpg').read_bytes()).decode()
  t=v[k]
  tests[-1][k]='Selection '+str(t['a'])+'–'+str(t['b'])+'. Scroll offset '+str(t['scroll'][0][1])+' px.'
rows=[dict(id='scroll360',label='Errata · Manuscript position',model=md['model'],apps=apps,tests=tests,samples=samples,task='Scroll midway down a long manuscript. Select a line, switch stories and come back. Replay tests shows the same steps on both sides.')]
html=get(Path('../research-355/visual.html'))
a=html.index('<optgroup')
b=html.index('<optgroup label="Long manuscript">')
c=html.index('<optgroup label="Offline chat">')
Path('visual.html').write_text(html[:a]+html[b:c]+html[html.index('</select>'):],encoding='utf8')
Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
s=get(root/'compare.py')
s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('355','360').replace('Replay shows native browser captures.','One version skips resizing hidden editors. Replay shows native browser captures.').replace(' s=responsive(s)'," s=s.replace('Skill on ','Scroll repair on ').replace('model,skill,','model,scroll_repair,')\n s=responsive(s)")
import textwrap
exec(textwrap.dedent(s))
