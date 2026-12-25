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
 if k=='send' and isinstance(cfg[n][k],list):locate(p,n,k).click();p.wait_for_timeout(380)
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
from special import one
def readall(p,n):return one(p,n) if cfg[n].get('single') else [val(locate(p,n,k)) for k in fields]
grips=read(root/'grips.json')
def angles(p,n):
 return [float(locate(p,n,k).evaluate("e=>('value' in e ? e.value : (e.getAttribute('aria-valuenow')||e.innerText)).replace('−','-').match(/-?[0-9]+(?:[.][0-9]+)?/)[0]")) for k in ('left','right')]
def gesture(p,spec,release=True):
 x,y,dx,dy=spec
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx,y+dy,steps=12)
 if release:p.mouse.up()
def ready(p):
 p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(350)
def runone(b,n,m):
 f=out/(n+'.html');path=dest/(n+'.'+m+'.json')
 if path.exists():return
 r=dict(app=n,mode=m,source=matches(f)['output'],dialogs=[])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def openpage():
   q=tab()
   def accept(d):
    r['dialogs'].append([d.type,d.message[:120]])
    d.accept('Edition 71' if d.type=='prompt' else None)
   q.on('dialog',accept);q.wait_for_timeout(600);return q
  def snap(k,history=False):
   p.wait_for_timeout(430)
   a=r[k]=dict(sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78)))
   a['screen']=p.locator('body').inner_text()
   if not history:
    a.update(angles=angles(p,n),values=readall(p,n),sent=locate(p,n,'log').text_content().count('Send 54.' if m=='chat' else 'Proof 83'))
   return a
  def edit(j):
   for k,text in zip(fields,[f'Label {j}. ',f'Essay {j}. ',f'Proof {j}.']):insert(p,n,k,text)
  def focus():
   t=show(p,n,'essay' if m=='essay' else 'label');t.click()
  try:
   p=openpage();r['initial']=readall(p,n)
   if m=='chat':
    for k,t in zip(fields,['Gold 39. ','Leaf 42. ','Send 54.']):insert(p,n,k,t)
    snap('before');click(p,n,'send');snap('sent')
    insert(p,n,'chat','Draft 67.');snap('draft')
    p.keyboard.press('Control+z');snap('undo')
    p.keyboard.press('Control+z');snap('again')
    p.keyboard.press('Control+Shift+z');snap('redo')
    p.close();p=openpage();show(p,n,'chat');snap('reopen')
   elif m=='cross':
    edit(71);snap('edited');focus();p.keyboard.press('Control+z');snap('undo')
    p.keyboard.press('Control+Shift+z');snap('redo')
   elif m=='switch':
    edit(71);snap('first');click(p,n,'other');edit(89);snap('second');click(p,n,'home')
    show(p,n,'chat');snap('return');insert(p,n,'chat','Last. ');p.close(run_before_unload=False)
    p=openpage();show(p,n,'chat');snap('reopen');click(p,n,'other');show(p,n,'chat');snap('other')
   else:
    for k,text in zip(fields,['Label 71. ','Essay 71. ']):insert(p,n,k,text)
    if cfg[n].get('reloadSave'):
     snap('blocked');assert locate(p,n,'save').is_disabled()
     p.reload(timeout=16000);p.wait_for_timeout(850);snap('refresh');assert locate(p,n,'save').is_enabled()
    click(p,n,'save');snap('edition')
    ready(p);gesture(p,grips[n]['left']);p.wait_for_timeout(450)
    edit(83);click(p,n,'send');insert(p,n,'chat','Review 94.');snap('latest')
    click(p,n,'history');snap('history',True);click(p,n,'restore')
    show(p,n,'chat');snap('restored')
    if m=='boundary':
     insert(p,n,'label','Glass 37. ');snap('typed')
     for stage in ('undoTyping','undoEdition','redoEdition','redoTyping'):
      p.keyboard.press('Control+z' if stage.startswith('undo') else 'Control+Shift+z');snap(stage)
    elif m=='button':
     t=p.get_by_role('button',name=re.compile('^Undo( restore)?$',re.I))
     r['offered']=t.count()==1 and t.is_visible() and t.is_enabled()
     if r['offered']:t.click()
     snap('after')
    elif m=='restore':
     p.close();p=openpage();show(p,n,'chat');snap('reopen');click(p,n,'versions');snap('versions',True)
     if cfg[n].get('recover'):
      click(p,n,'recover');show(p,n,'chat');snap('recovered')
    else:
     focus();p.keyboard.press('Control+z');snap('undo');p.keyboard.press('Control+Shift+z');snap('redo')
  except Exception as e:
   r['issue']=str(e)[:360]
   if not p.is_closed():
    p.screenshot(path=path.with_suffix('.issue.jpg'))
    path.with_suffix('.dom').write_text(p.locator('body').inner_text()[-950:],encoding='utf8')
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue','ok'),errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   if len(sys.argv)>1 and sys.argv[1] not in n:continue
   for m in sys.argv[2:] or modes:runone(b,n,m)







