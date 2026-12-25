from make import *
from check import *
import render429,base64
here=Path.cwd()
shots=here/'shots'
def build():
 assert not Path('Review.html').exists()
 html=get(root/'visual.html')
 steps=dict(start='1 · Start',left='1 · Move first flap',before='2 · Check first flap',right='2 · Move second flap',**{'return':'1 · Return'},undo='1 · Undo',redo='1 · Redo',peer='2 · Check changes',reopen='3 · Reopen')
 tags='<optgroup label="Two flap edits">'+''.join('<option value="'+key+'">'+label+'</option>' for key,label in steps.items())+'</optgroup>'
 Path('visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 row=dict(id='pose429',label='Folio · Linked flaps',model='Same design, different storage',apps=[],tests=[],samples=[],task='Open Link tab on either side. Move the left stall in the original, then the right stall in its linked tab. Return to the original. Try Undo and Redo there. Which version keeps both changes?')
 for k in ['initial','split']:
  f=here/'cases'/(k+'.html')
  data=read(shots/(k+'.json'))
  assert data['source']==sha(f.read_bytes()) and not data['errors']
  row['apps'].append(render429.app(f));tests={};pics={}
  for step in steps:
   img=(shots/(k+'.'+step+'.jpg')).read_bytes()
   v=data[step]
   assert sha(img)==v['image']
   pics[step]=base64.b64encode(img).decode()
   tests[step]=f"Left {v['angles'][0]:g}° · Right {v['angles'][1]:g}° · Draft {v['values'][2]}"
  row['tests'].append(tests);row['samples'].append(pics)
 render429.build([row],'Review')
if __name__=='__main__':build()
