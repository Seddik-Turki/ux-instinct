from make import *
from check import *
import render433,base64
here=Path.cwd()
shots=here/'shots'
def build():
 assert not Path('Review.html').exists()
 html=get(root/'visual.html')
 steps=dict(start='Start',left='Move first backrest',right='Move second backrest',undo='Undo',redo='Redo',**{'turn'+str(i):'Camera view '+str(i+1) for i in range(5)},reopen='Reopen')
 tags='<optgroup label="3D geometry">'+''.join('<option value="'+key+'">'+label+'</option>' for key,label in steps.items())+'</optgroup>'
 Path('visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 row=dict(id='depth433',label='Poolside · Surface visibility',model='Matched geometry',apps=[],tests=[],samples=[],task='Orbit each lounger, drag both cushions, and compare where the seat meets the backrests. Which version makes the visible parts easier to grab? Replay tests shows identical camera movements.')
 for k in ['initial','split']:
  f=here/'cases'/(k+'.html')
  data=read(shots/(k+'.json'))
  assert data['source']==sha(f.read_bytes()) and not data['errors']
  row['apps'].append(render433.app(f));tests={};pics={}
  for step in steps:
   img=(shots/(k+'.'+step+'.jpg')).read_bytes()
   v=data[step]
   assert sha(img)==v['image']
   pics[step]=base64.b64encode(img).decode()
   tests[step]=f"Angle controls {v['angles'][0]:g}° and {v['angles'][1]:g}°"
  row['tests'].append(tests);row['samples'].append(pics)
 render433.build([row],'Review')
if __name__=='__main__':build()

