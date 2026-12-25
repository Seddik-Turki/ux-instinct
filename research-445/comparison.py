from repeat import *
import render442,base64,shutil
labels=dict(typed='Type Probe 28',restore='Open another copy',sent='Send',other='Type Fresh 33',typedAgain='Type Next 91',undo='Undo',again='Undo again',redo='Redo',reopen='Open again')
labels['return']='Return to the first tab'
def sequence(m):
 return ['typed','restore','sent']+(['other','return'] if m=='later' else (['return'] if m=='remote' else [])+['typedAgain','undo','again','redo'])+['reopen']
def pair(case):
 data={}
 for m in methods:
  path=base/name/(case+'-'+m+'.json')
  r=read(path)
  assert r['source']==sha((base/name/(case+'.html')).read_bytes()) and not r['errors']
  assert list(r['steps'])==sequence(m)
  for k,item in r['steps'].items():
   pic=path.with_suffix('.'+k+'.jpg')
   assert sha(pic.read_bytes())==item['image']
   data[m+'.'+k]=(pic,"Draft · "+(item['value'] or 'empty')+" · Sent copies "+str(item['count']))
 return data
def build():
 render442.lab=base
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+title+'">'+''.join('<option value="'+m+'.'+k+'">'+labels[k]+'</option>' for k in sequence(m))+'</optgroup>' for m,title in methods.items())
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='clear445',label='Sunyard · After sending',model='Matched prototype',apps=[],tests=[],samples=[],task='Send a message. Check the thread and the composer. Start the next message, Undo twice and Redo. Use Link tab to try sending a shared draft from a second tab.')
 for k in cases:
  data=pair(k)
  row['apps'].append(render442.app(base/name/(k+'.html')))
  row['tests'].append({id:text for id,(pic,text) in data.items()})
  row['samples'].append({id:base64.b64encode(pic.read_bytes()).decode() for id,(pic,text) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render442.build([row])
 s=get(p).replace('442-Review-v1','445-Review-v1').replace('Round 442 · Recovered drafts','Round 445 · After sending').replace('round442-','round445-').replace('Skill on ','Prototype on ').replace('1 and 2 are the original tabs. 3 is a fresh visit.','Both versions share a startup repair.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':build()
