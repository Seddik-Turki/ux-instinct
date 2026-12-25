from make import *
from check import *
import render430,base64
here=Path.cwd()
shots=here/'shots'
def build():
 assert not Path('Review.html').exists()
 html=get(root/'visual.html')
 steps=dict(start='1 · Start',story='1 · Edit story',before='2 · Check story',notes='2 · Edit notes',**{'return':'1 · Return'},undo='1 · Undo',redo='1 · Redo',peer='2 · Check changes',reopen='3 · Reopen')
 tags='<optgroup label="Two writing edits">'+''.join('<option value="'+key+'">'+label+'</option>' for key,label in steps.items())+'</optgroup>'
 Path('visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 row=dict(id='fields430',label='Folio · Story and notes',model='Same design, different storage',apps=[],tests=[],samples=[],task='Open Link tab on either side. Change the story in the original and the notes in its linked tab. Return to the original. Try Undo and Redo there. Which version keeps both changes?')
 for k in ['initial','split']:
  f=here/'cases'/(k+'.html')
  data=read(shots/(k+'.json'))
  assert data['source']==sha(f.read_bytes()) and not data['errors']
  row['apps'].append(render430.app(f));tests={};pics={}
  for step in steps:
   img=(shots/(k+'.'+step+'.jpg')).read_bytes()
   v=data[step]
   assert sha(img)==v['image']
   pics[step]=base64.b64encode(img).decode()
   tests[step]=' · '.join(label+(' changed' if marker in value else ' original') for label,marker,value in zip(['Story','Notes'],['Story 71.','Notes 82.'],v['values']))
  row['tests'].append(tests);row['samples'].append(pics)
 render430.build([row],'Review')
if __name__=='__main__':build()

