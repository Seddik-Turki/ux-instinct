from common import *
selectors=read(root/'selectors.json')
cfg={k:v for k,v in selectors.items() if 'startupFailure' not in v}
if len(sys.argv)>1 and sys.argv[1] in selectors and sys.argv[1] not in cfg:
 key=sys.argv[1]
 for width in (390,1280):
  app=out/(key+'.html')
  obs=read(app.with_suffix('.'+str(width)))
  assert obs['source']==matches(app)['output'] and any(selectors[key]['startupFailure'] in e for e in obs['errors'])
 print(key,'unavailable due to verified startup failure')
 sys.exit(0)
marker='Pollen 864 '
draft='Signal 419'
class VisiblePane:
 def __init__(self,p,loc,selector):self.p,self.loc,self.selector=p,loc,selector
 def __getattr__(self,k):
  if k!='is_visible' and not self.loc.is_visible():
   self.p.locator(self.selector).first.click()
   self.p.wait_for_timeout(280)
  return getattr(self.loc,k)
def getloc(p,key,name):
 sel=cfg[name][key]
 if (cfg[name].get('separate') or cfg[name].get('autoPane')) and key in ['chat','display','log'] and hasattr(p,'wait_for_timeout'):
  return VisiblePane(p,p.locator(sel).first,cfg[name]['scriptTab' if key=='display' else 'chatTab'])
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
