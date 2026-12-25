from exercise import *
from common import root,read
import base64,render435
names={'suffix':'Add at end','prefix':'Add at start','replace':'Replace everything'}
labels=['1 · Start','1 · Add Mint','2 · Open','2 · Add Amber','1 · Return','1 · Undo','2 · Check','1 · Redo','2 · Check again','1 · Undo again','3 · Reopen']
def build():
 assert not (here/'Review.html').exists()
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+step+'">'+text+'</option>' for step,text in zip(steps,labels,strict=True))+'</optgroup>' for m,label in names.items())
 (here/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 row=dict(id='writing435',label='Poolside · One paragraph',model='Matched design',apps=[],tests=[],samples=[],task='Type Mint at the beginning of the description. Open Link tab and add Amber at the end. Return to the original, focus the description and press Ctrl+Z. Which word disappears? Try Redo. Then try replacing the whole paragraph in the linked tab.')
 for k in ['initial','split']:
  f=here/'cases'/(k+'.html')
  row['apps'].append(render435.app(f))
  tests={};pics={}
  for m in names:
   data=read(folder/(k+'.'+m+'.json'))
   assert data['source']==sha(f.read_bytes()) and not data['errors']
   for step in steps:
    key=m+'.'+step
    d=data[step]
    img=(folder/(k+'.'+key+'.jpg')).read_bytes()
    assert sha(img)==d['image']
    pics[key]=base64.b64encode(img).decode()
    tests[key]=' · '.join(s+(' present' if s in d['value'] else ' absent') for s in ['Mint 71','Amber 82'])
  row['samples'].append(pics);row['tests'].append(tests)
 render435.build([row],'Review')
if __name__=='__main__':build()
