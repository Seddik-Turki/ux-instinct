from common import *
dest=root/'checks';dest.mkdir(exist_ok=True)
cfg=read(root/'selectors.json')
fields=['label','essay','chat']
modes={'cross':['edited','undo','redo'],'switch':['first','second','return','reopen','other'],'restore':['edition','latest','history','restored','reopen','versions'],'undo':['latest','restored','undo','redo']}
def node(p,s):
 if type(s)==list:return p.frame_locator(s[0]).locator(s[1]).first
 return p.locator(s).first
def locate(p,n,k):
 s=cfg[n][k]
 if isinstance(s,list) and 'PROJECT' in s[0]:s=[s[0].replace('PROJECT',p.locator(cfg[n]['active']).first.inner_text().strip().split()[0]),s[1]]
 if 'ROOM' in s:s=s.replace('ROOM','orchard' if 'Orchard' in p.locator('.entry.active').inner_text() else 'salt-lines')
 return node(p,s)
def actions(p,seq):
 if isinstance(seq,str):seq=[seq]
 for s in seq:
  if s.startswith('?') and not node(p,s[1:]).is_visible():continue
  if s.startswith('='):p.keyboard.insert_text(s[1:])
  elif s.startswith('@'):p.keyboard.press(s[1:])
  else:node(p,s.lstrip('?')).click()
  p.wait_for_timeout(230)
def click(p,n,k):
 if k=='send' and cfg[n].get('enterFallback') and locate(p,n,k).is_disabled():
  show(p,n,'chat').press('Enter');p.wait_for_timeout(400)
 elif k=='send' and isinstance(cfg[n][k],list):locate(p,n,k).click();p.wait_for_timeout(380)
 else:actions(p,cfg[n][k])
def show(p,n,k):
 if cfg[n].get('single') and k!='chat' and not p.locator('#'+k+'Tab.active').count():p.locator('#'+k+'Tab').click()
 t=locate(p,n,k)
 if cfg[n].get('toggle') and not t.is_visible():actions(p,cfg[n]['toggle'][k])
 elif isinstance(cfg[n][k],list) and k in cfg[n].get('tabs',{}):
  tab=node(p,cfg[n]['tabs'][k]);
  if tab.get_attribute('aria-selected')!='true':tab.click();p.wait_for_timeout(210)
 elif not t.is_visible():actions(p,cfg[n].get('tabs',{}).get(k,[]))
 return t
def val(t):return t.evaluate("e=>('value' in e?e.value:e.innerText).replaceAll('\\r','')")
def insert(p,n,k,s):
 t=show(p,n,k);t.click();t.press('Control+Home');p.keyboard.insert_text(s);p.wait_for_timeout(120)

def readall(p,n):return [val(t) if not cfg[n].get('lazy') or t.count() else '' for k in fields for t in [locate(p,n,k)]]
grips=read(root/'grips.json')
def angles(p,n):
 if cfg[n].get('angleTitles'):
  return [float(re.search(r'([0-9.]+)°',locate(p,n,k).get_attribute('title'))[1]) for k in ('left','right')]
 return [float(locate(p,n,k).evaluate("e=>('value' in e ? e.value : (e.getAttribute('aria-valuenow')||e.innerText)).replace('−','-').match(/-?[0-9]+(?:[.][0-9]+)?/)[0]")) for k in ('left','right')]
def gesture(p,spec,release=True):
 x,y,dx,dy=spec
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx,y+dy,steps=12)
 if release:p.mouse.up()
def ready(p,n):
 if cfg[n].get("scene"):actions(p,cfg[n]["scene"])
 p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(350)
