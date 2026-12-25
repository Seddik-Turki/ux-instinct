from overlap import *
class Restart:
 def __init__(self,edge,saved):
  self.edge=edge
  self.state={'origins':[{'origin':'https://trial.invalid','localStorage':[dict(name=k,value=v) for k,v in saved]}],'cookies':[]}
 def new_context(self,**options):return self.edge.new_context(storage_state=self.state,**options)
def inspect(p,name):
 def click(sel):
  p.locator(sel).first.click(timeout=2700)
  t.wait(p,190)
 def read_all(buttons,text,close=None):
  entries=[]
  for ctrl in p.locator(buttons).all():
   ctrl.click(timeout=2600)
   t.wait(p,180)
   entries.append(p.locator(text).first.inner_text())
   if close:click(close)
  return entries
 if name=='cue-astra-control':
  click('#historyTitle')
  return read_all('#versionList button','#preview')
 if name=='cue-sol-control':
  click('#versions-button')
  return read_all('button:visible:text-is("Preview")','#version-preview')
 from versions import browse
 return browse(p,name)
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for name in cfg:
   if not name.endswith(sys.argv[1]):continue
   t.cfg=cfg[name]
   f=item(name)
   verify(f)
   dest=work/'outputs'/(name+'.history')
   if dest.exists():continue
   source=work
   state=read(source/'outputs'/(name+'.restore'))
   with application(Restart(browser,state['saved']),f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:
     p=tab()
     t.go(p,0)
     r['opened']=snap(p)
     r['matches']=r['opened']==state['moon']
     texts=inspect(p,name)
     if 'editedFull' in state:
      r['exactPrevious']=state['editedFull'] in texts
      r['exactRestored']=state['restoredFull'] in texts
     r['previews']=[v[:32] for v in texts]
     r['priorVisible']=any(v.startswith(a+' ') for v in texts)
     r['restoredVisible']=any(v.startswith(state['moon'][0]) for v in texts)
    except Exception as e:r['issue']=repr(e)[:140]
    print(name,r,flush=True)
    dest.write_text(json.dumps(r))
  browser.close()
