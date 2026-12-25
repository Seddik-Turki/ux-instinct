from compare import *
import base64,render449,shutil
steps=groups['draft']
labels=['Type Order 84','Open second tab','Send there','Return to first tab','Type Next 95','Undo','Undo again','Redo','Reopen']
def pair(case):
 f=prepare(case);res={}
 for i in [1,2,3]:
  path=f.parent/str(i)/(stem+'.draft.json')
  r=read(path)
  assert not r['errors'] and r['source']==sha(f.read_bytes())
  for k in steps:
   img=path.with_suffix('.'+k+'.jpg')
   assert sha(img.read_bytes())==r[k]['image']
   res[f'run{i}.'+k]=img,"Draft · "+(r[k]['texts'][2] or 'empty')+" · Sent copies ×"+str(r[k]['sent'])
 return res
def build():
 render449.lab=base
 html=get(root/'base.html')
 tags=''.join(f'<optgroup label="Send in another tab · Run {i}">'+''.join(f'<option value="run{i}.{k}">{title}</option>' for k,title in zip(steps,labels,strict=True))+'</optgroup>' for i in [1,2,3])
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='redo456',label='Foldline · Next draft',model='Matched prototype',apps=[],tests=[],samples=[],task='In Chat, type Order 84. Use Link tab and send from that second tab. Back here, type Next 95. Undo twice and Redo once. Compare the draft with the sent message. Replay tests show three native browser runs.')
 for case in cases:
  data=pair(case)
  row['apps'].append(render449.app(prepare(case)))
  row['tests'].append({k:t for k,(img,t) in data.items()})
  row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() for k,(img,t) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render449.build([row])
 p.write_text(get(p).replace('449-Review-v1','456-Review-v1').replace('Round 449 · Folding screens','Round 456 · Next draft').replace('round449-','round456-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':build()
