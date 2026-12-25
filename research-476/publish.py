from derive import *
import chat,typing_test,render449,base64,shutil
from natural import browser
from probe import locate,show,val
def samples(name):
 f=lab/name/src.name
 assert matches(f)['parent']==matches(src)['output']
 assert f.read_bytes()==(src.read_bytes() if name=='original' else patch(get(src)).encode())
 batch={}
 for mod in [chat,typing_test]:
  mod.folder=lab/(name+'-'+mod.__name__)
  pics,stats=mod.inspect_case(f)
  r=read(mod.folder/(n+'.json'))
  assert not r['errors'] and stats['once'] and stats['empty']
  assert r['redo']['text']==r['reopen']['text']==(mod.second if name=='rebind' else mod.first*2)
  batch.update(pics)
 return batch
def build():
 render449.lab=lab
 html=get(root/'base.html')
 (lab/'visual.html').write_text(html[:html.index('<optgroup')]+chat.options()+typing_test.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',lab/'visual.js')
 row=dict(id='composer476',label='Folio · Composer history',model='Matched prototype',apps=[],tests=[],samples=[],task='Send one message. Type a different draft. Press Undo twice, then Redo once. Check the draft and the number of sent copies.')
 for name in ['original','rebind']:
  data=samples(name)
  row['apps'].append(render449.app(lab/name/src.name))
  row['tests'].append({k:t for k,(img,t) in data.items()})
  row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() for k,(img,t) in data.items()})
 p=lab/'Review.html'
 assert not p.exists()
 render449.build([row])
 p.write_text(get(p).replace('475-Review-v1','476-Review-v1').replace('Round 475 · Cabinet studio','Round 476 · Composer history').replace('round475-','round476-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':build()
