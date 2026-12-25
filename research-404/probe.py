from common import *
dest=root/'checks';dest.mkdir(exist_ok=True)
cfg=read(root/'selectors.json')
fields=['intro','script','chat']
groups={'layout':['1280','680','390'],'intro':['local','undo','redo'],'cross':['all','undo','redo'],'stories':['first','second','return','reopen','sent','final','other'],'peer':['draft','peer','send','back','reload']}
labels=['Screen widths','Rationale only','Three editors','Two prototypes','Second tab']
def locate(p,n,k):
 sel=cfg[n][k]
 if type(sel)==list and 'PROJECT' in sel[0]:sel=[sel[0].replace('PROJECT',p.locator('iframe[title*="chat message"]:visible').first.get_attribute('title').split()[0]),sel[1]]
 if type(sel)==list:
  return p.frame_locator(sel[0]).locator(sel[1]).first
 return p.locator(sel).first
def show(p,n,k):
 if cfg[n].get('single') and k in ('intro','script'):
  target='#designTab' if k=='intro' else '#fabricationTab'
  if p.locator(target).get_attribute('aria-selected')!='true':p.locator(target).click()
  if not p.locator('#noteInput').is_visible():p.locator('#editNote').click()
 if cfg[n].get('pencil') and k in ('intro','script') and not locate(p,n,k).get_attribute('contenteditable'):p.locator('.edit').nth(int(k=='script')).click()
 tab=cfg[n].get('tabs',{}).get(k)
 if tab:
  target=cfg[n][k]
  if type(target)==list and 'PROJECT' in target[0]:target=[target[0].replace('PROJECT',p.locator('iframe[title*="chat message"]:visible').first.get_attribute('title').split()[0]),target[1]]
  node=p.locator(target[0] if type(target)==list else target).first
  if not node.is_visible():
   p.locator(tab).first.click();p.wait_for_timeout(220)
 return locate(p,n,k)
def val(t):
 return t.evaluate("e=>('value' in e?e.value:e.innerText).replaceAll('\\r','')")
def readall(p,n):
 if cfg[n].get('single'):
  # Capture hidden copy from persisted data so checking the sibling does not change focus.
  key=p.locator('.prototype.active').inner_text().strip().split()[0].lower()
  data=p.evaluate('key=>JSON.parse(localStorage.getItem("knuckle.workbench.v1")||"{}")[key]',key)
  if not data and hasattr(p,'_originalCopy'):data=p._originalCopy.copy()
  if not data:
   p.locator('#fabricationTab').click();other=p.locator('#noteText').text_content()
   p.locator('#designTab').click();data=dict(design=p.locator('#noteText').text_content(),fabrication=other)
   p._originalCopy=data
  if p.locator('#noteInput').is_visible():
   data[p.locator('.tab.active').get_attribute('data-tab')]=val(p.locator('#noteInput'))
  return [data['design'],data['fabrication'],val(locate(p,n,'chat'))]
 return [val(locate(p,n,k)) for k in fields]
def insert(p,n,k,s):
 if cfg[n].get('single') and k=='chat' and p.locator('#noteInput').is_visible():p.locator('#saveNote').click()
 t=show(p,n,k);t.click();t.press('Control+Home');p.keyboard.insert_text(s)
def click(p,n,k):
 if k=='send' and k not in cfg[n]:locate(p,n,'chat').press('Enter')
 else:show(p,n,k).click()
 p.wait_for_timeout(410)
def check(b,f,mode):
 n=f.stem;path=dest/(n+'.'+mode+'.json')
 if path.exists():return
 result=dict(source=matches(f)['output'],mode=mode)
 with application(b,f,1280) as (tab,errors):
  result['errors']=errors
  def snap(p,k):
   if mode=='peer' or k in ('reopen','sent','final','other','return'):show(p,n,'chat')
   p.wait_for_timeout(230)
   r=result[k]={'values':readall(p,n)}
   if 'log' in cfg[n]:r['log']=locate(p,n,'log').inner_text()
   r['sha']=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=80))
   return r['values']
  def write(p,j):
   for k,text in zip(fields,[f'Studio {j}. ',f'Cue {j}. ',f'Line {j} ready.']):insert(p,n,k,text)
  try:
   p=tab();p.wait_for_timeout(700);result['initial']=initial=readall(p,n)
   if mode in ['intro','cross']:
    if mode=='intro':insert(p,n,'intro','Studio 71. ')
    else:write(p,71)
    result['expected']=['Studio 71. '+initial[0]]+([ 'Cue 71. '+initial[1],'Line 71 ready.'+initial[2]] if mode=='cross' else initial[1:])
    snap(p,'local' if mode=='intro' else 'all')
    t=show(p,n,'intro') if mode=='cross' else locate(p,n,'intro')
    if mode=='cross':t.click()
    p.keyboard.press('Control+z');snap(p,'undo')
    p.keyboard.press('Control+Shift+z');snap(p,'redo')
   if mode=='stories':
    write(p,71);snap(p,'first')
    if 'save' in cfg[n]:click(p,n,'save')
    click(p,n,'other');result['otherInitial']=readall(p,n);write(p,89);snap(p,'second')
    if 'save' in cfg[n]:click(p,n,'save')
    click(p,n,'home');snap(p,'return')
    insert(p,n,'chat','Now. ');p.close(run_before_unload=False)
    p=tab();snap(p,'reopen')
    if not val(locate(p,n,'chat')).strip():insert(p,n,'chat','Now. Line 71 ready.')
    result['sending']=val(locate(p,n,'chat'));click(p,n,'send');snap(p,'sent')
    p.close();p=tab();snap(p,'final');click(p,n,'other');snap(p,'other')
   if mode=='peer':
    insert(p,n,'chat','Test the hinge.');p.wait_for_timeout(800);snap(p,'draft')
    q=tab();snap(q,'peer')
    if not val(locate(q,n,'chat')).strip():insert(q,n,'chat','Test the hinge.')
    click(q,n,'send');snap(q,'send')
    p.bring_to_front();p.wait_for_timeout(500);snap(p,'back')
    p.close();q.close();snap(tab(),'reload')
  except Exception as e:result['issue']=str(e)[:300]
 path.with_suffix('.issue' if 'issue' in result else '.json').write_text(json.dumps(result))
 print(n,mode,result.get('issue','ok'),errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   if sys.argv[1:] and n not in sys.argv[1:]:continue
   for m in list(groups)[1:]:check(b,out/(n+'.html'),m)
  b.close()



