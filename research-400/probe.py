from common import *
dest=root/'checks';dest.mkdir(exist_ok=True)
cfg=read(root/'selectors.json')
fields=['intro','script','chat']
groups={'layout':['1280','680','390'],'intro':['local','undo','redo'],'cross':['all','undo','redo'],'stories':['first','second','return','reopen','sent','final','other'],'peer':['draft','peer','send','back','reload']}
labels=['Screen widths','Introduction only','Three editors','Two stories','Second tab']
def locate(p,n,k):
 sel=cfg[n][k]
 if type(sel)==list:
  return p.frame_locator(sel[0]).locator(sel[1]).first
 return p.locator(sel).first
def val(t):
 return t.evaluate("e=>('value' in e?e.value:e.innerText).replaceAll('\\r','')")
def readall(p,n):return [val(locate(p,n,k)) for k in fields]
def insert(p,n,k,s):
 t=locate(p,n,k);t.click();t.press('Control+Home');p.keyboard.insert_text(s)
def click(p,n,k):
 if k=='send' and k not in cfg[n]:locate(p,n,'chat').press('Enter')
 else:locate(p,n,k).click()
 p.wait_for_timeout(410)
def check(b,f,mode):
 n=f.stem;path=dest/(n+'.'+mode+'.json')
 if path.exists():return
 result=dict(source=matches(f)['output'],mode=mode)
 with application(b,f,1280) as (tab,errors):
  result['errors']=errors
  def snap(p,k):
   p.wait_for_timeout(230)
   r=result[k]={'values':readall(p,n)}
   if 'log' in cfg[n]:r['log']=locate(p,n,'log').inner_text()
   r['sha']=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=80))
   return r['values']
  def write(p,j):
   for k,text in zip(fields,[f'Studio {j}. ',f'Cue {j}. ',f'Line {j} ready.']):insert(p,n,k,text)
  try:
   p=tab();result['initial']=initial=readall(p,n)
   if mode in ['intro','cross']:
    if mode=='intro':insert(p,n,'intro','Studio 71. ')
    else:write(p,71)
    result['expected']=['Studio 71. '+initial[0]]+([ 'Cue 71. '+initial[1],'Line 71 ready.'+initial[2]] if mode=='cross' else initial[1:])
    snap(p,'local' if mode=='intro' else 'all')
    t=locate(p,n,'intro')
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
    insert(p,n,'chat','Confirm the ferry slot.');p.wait_for_timeout(800);snap(p,'draft')
    q=tab();snap(q,'peer')
    if not val(locate(q,n,'chat')).strip():insert(q,n,'chat','Confirm the ferry slot.')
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
