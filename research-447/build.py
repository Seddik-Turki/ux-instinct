from pathlib import Path
prev=Path('../research-445')
s=(prev/'comparison.py').read_text(encoding='utf8')
s="""from test_ids import *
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
"""+s[s.index('def build():'):]
s=s[:s.index("task='")]+"task='Open History and close it. Switch to Chat and try sending a message. Compare the results in Replay tests at three screen sizes.')"+s[s.index('\n for k in cases:'):]
s=s.replace('445','447').replace('clear447','icons447').replace('After sending','History and chat').replace('Both versions share a startup repair.','The same app appears on both sides with a single change to icon identifiers.')
Path('comparison.py').write_text(s,encoding='utf8')
s=(prev/'verify.py').read_text(encoding='utf8').replace('/445/','/447/')
s=s[:s.index('   _,t,send')] + """   z.click('[data-tab=chat]');p.wait_for_timeout(400)
   t=z.locator('#messageInput')
   assert t.is_visible()==(case=='prefixed')
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(550)
   assert t.is_visible()==(case=='prefixed')
""" + s[s.index('   with p.context.expect_page()'):]
s=s[:s.index('   assert val(controls')] + """   assert q.locator('iframe').element_handle().content_frame().locator('#editor').is_visible()
""" + s[s.index('   q.close()'):]
Path('verify.py').write_text(s,encoding='utf8')
