from common import *
cfg=read(root/'selectors.json')
marker='Pollen 864 '
draft='Signal 419'
def getloc(p,key,name):
 sel=cfg[name][key]
 if sel.startswith('inside:'):
  _,frame,button=sel.split('|')
  return p.frame_locator(frame+':visible').first.locator(button).first
 if sel.startswith('frame:'):return p.frame_locator(sel[6:]+':visible').first.locator('textarea:visible,input:visible').first
 return p.locator(sel).first
class Rich:
 def __init__(self,loc):self.loc=loc
 def __getattr__(self,k):return getattr(self.loc,k)
 def input_value(self,**kw):return self.loc.evaluate("e=>e.textContent",**kw)
def fields(p,name):
 n=getloc(p,'note',name)
 return [Rich(n) if cfg[name].get('rich') else n,getloc(p,'chat',name)]
def values(p,name):
 return [x.input_value(timeout=3200) for x in fields(p,name)]
def interact(p,key,name):
 if cfg[name].get('panes') and key in ('start','home','other'):
  index=1 if key=='other' else 0
  for kind in ('care','chat'):
   select=p.locator('.pane[aria-labelledby='+kind+'-title] select')
   if select.count():select.select_option(index=index)
   else:p.locator('[data-open='+kind+']').nth(index).click(timeout=5000)
   p.wait_for_timeout(460)
  return
 if key=='edit' and cfg[name].get('scriptTab') and not getloc(p,'edit',name).is_visible() and not fields(p,name)[0].is_visible():interact(p,'scriptTab',name)
 if key=='edit' and not getloc(p,key,name).is_visible() and fields(p,name)[0].is_visible():return
 if key=='move' and 'openOrder' in cfg[name] and not getloc(p,key,name).is_visible():interact(p,'openOrder',name)
 getloc(p,key,name).click(timeout=7000)
 p.wait_for_timeout(430)
 if key in ('home','other'):
  for sel in cfg[name].get('drawers',[]):
   if p.locator(sel).get_attribute('aria-expanded')=='false':
    p.locator(sel).click()
    p.wait_for_timeout(440)
 if key in ('home','other') and cfg[name].get('chatTab'):
  interact(p,'scriptTab',name)
  interact(p,'chatTab',name)
def write(p,t,s):
 t.click()
 t.press('Control+Home')
 p.keyboard.insert_text(s)
 p.wait_for_timeout(320)
def begin(tab,name,r):
 p=tab()
 p.wait_for_timeout(530)
 if cfg[name].get('start'):interact(p,'start',name)
 initial=r['initial']=values(p,name)
 assert initial[0] and initial[1]=='',initial[1][:40]
 return p,initial[0]
def history(tab,name,r):
 p,a=begin(tab,name,r)
 n,m=fields(p,name)
 write(p,n,marker)
 write(p,m,draft)
 r['edited']=values(p,name)
 assert r['edited']==[marker+a,draft]
 for i,(j,key,expected) in enumerate([(0,'Control+z',[a,draft]),(1,'Control+z',[a,'']),(0,'Control+Shift+z',[marker+a,'']),(1,'Control+Shift+z',[marker+a,draft])]):
  x=fields(p,name)[j]
  x.click()
  p.keyboard.press(key)
  p.wait_for_timeout(345)
  state=r['after'+str(i)]=values(p,name)
  r['step'+str(i)]=expected==state and x.evaluate('x=>x===document.activeElement && document.hasFocus()')
 r['all']=all(r['step'+str(i)] for i in range(4))
def recover(tab,name,r):
 p,a=begin(tab,name,r)
 n,m=fields(p,name)
 write(p,n,marker)
 write(p,m,draft)
 p.wait_for_timeout(1250)
 interact(p,'other',name)
 r['other']=values(p,name)
 r['separate']=marker not in r['other'][0] and r['other'][0]!=a and r['other'][1]==''
 interact(p,'home',name)
 r['back']=values(p,name)
 r['switch']=r['back']==[marker+a,draft]
 p.wait_for_timeout(620)
 p.close()
 q=tab()
 q.wait_for_timeout(720)
 interact(q,'home',name)
 r['opened']=values(q,name)
 r['notes']=r['opened'][0]==marker+a
 r['draft']=r['opened'][1]==draft
def send(tab,name,r):
 p,a=begin(tab,name,r)
 n,m=fields(p,name)
 write(p,n,marker)
 write(p,m,draft)
 interact(p,'toggle',name)
 r['offline']=getloc(p,'toggle',name).evaluate("e=>[e.innerText,e.getAttribute('aria-label'),e.checked]")
 interact(p,'send',name)
 p.wait_for_timeout(740)
 r['sent']=values(p,name)
 r['cleared']=r['sent']==[marker+a,'']
 for i in range(3):
  interact(p,'toggle',name)
  p.wait_for_timeout(960)
 r['count']=getloc(p,'log',name).inner_text().count(draft)
 r['once']=r['count']==1
 x=fields(p,name)[1]
 x.click()
 p.keyboard.press('Control+z')
 p.wait_for_timeout(510)
 r['afterUndo']=values(p,name)
 r['retired']=r['cleared'] and r['afterUndo']==[marker+a,'']
 p.close()
 q=tab()
 q.wait_for_timeout(740)
 interact(q,'home',name)
 r['reopened']=values(q,name)
 r['durable']=getloc(q,'log',name).inner_text().count(draft)==1 and r['reopened']==[marker+a,'']
def cross(tab,name,r):
 p,a=begin(tab,name,r)
 q=tab()
 q.wait_for_timeout(530)
 interact(q,'home',name)
 write(p,fields(p,name)[0],marker)
 p.wait_for_timeout(1100)
 write(q,fields(q,name)[1],draft)
 q.wait_for_timeout(1100)
 q.close()
 p.close()
 u=tab()
 u.wait_for_timeout(680)
 interact(u,'home',name)
 r['end']=values(u,name)
 r['both']=r['end']==[marker+a,draft]
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in cfg:
   if len(sys.argv)>1 and not any(v in name for v in sys.argv[1:]):continue
   f=out/(name+'.html')
   matches(f)
   for fn in [history,recover,send,cross]:
    dst=f.with_suffix('.'+fn.__name__)
    if dst.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:fn(tab,name,r)
     except Exception as ex:r['issue']=repr(ex)[:220]
     dst.write_text(json.dumps(r))
     print(dst.name,{k:v for k,v in r.items() if type(v)==bool or k in ('errors','issue','count','offline')},flush=True)
  b.close()







