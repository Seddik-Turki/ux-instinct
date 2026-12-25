from test_ids import *
from playwright.sync_api import sync_playwright
import render442,base64,shutil
name='.'
methods={str(w):str(w)+' px' for w in [1280,680,390]}
labels=dict(start='Start',history='Click History',chat='Open Chat',send='Try sending')
def sequence(m):return list(labels)
def pair(case):
 data={}
 for m in methods:
  path=base/(case+m+'.json')
  r=read(path)
  assert r['source']==sha(prepare(case).read_bytes()) and not r['errors']
  assert list(r['steps'])==sequence(m)
  for k,item in r['steps'].items():
   pic=path.with_suffix('.'+k+'.jpg')
   assert sha(pic.read_bytes())==item['image']
   fixed=case=='prefixed'
   assert item['history']==(fixed and k=='history') and item['chat']==(fixed and k in ['chat','send']) and item['count']==int(fixed and k=='send')
   data[m+'.'+k]=(pic,"History "+('open' if item['history'] else 'closed')+" · Chat "+('visible' if item['chat'] else 'hidden')+" · Sent copies "+str(item['count']))
 return data
def build():
 render442.lab=base
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+title+'">'+''.join('<option value="'+m+'.'+k+'">'+labels[k]+'</option>' for k in sequence(m))+'</optgroup>' for m,title in methods.items())
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='icons447',label='Sunyard · History and chat',model='Matched prototype',apps=[],tests=[],samples=[],task='Open History and close it. Switch to Chat and try sending a message. Compare the results in Replay tests at three screen sizes.')
 for k in cases:
  data=pair(k)
  row['apps'].append(render442.app(base/name/(k+'.html')))
  row['tests'].append({id:text for id,(pic,text) in data.items()})
  row['samples'].append({id:base64.b64encode(pic.read_bytes()).decode() for id,(pic,text) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render442.build([row])
 s=get(p).replace('442-Review-v1','447-Review-v1').replace('Round 442 · Recovered drafts','Round 447 · History and chat').replace('round442-','round447-').replace('Skill on ','Prototype on ').replace('1 and 2 are the original tabs. 3 is a fresh visit.','The same app appears on both sides with a single change to icon identifiers.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':build()
