from probe import *
steps=['before','sent','draft','undo','again','redo','reopen']
def record(f):
 return root/'sent'/(f.parent.parent.name+'-'+f.stem+'.json')
def run(b,f):
 n=f.stem;path=record(f)
 if path.exists():return
 path.parent.mkdir(exist_ok=True)
 cfg[n]=read(f.parent.parent/'selectors.json')[n]
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(780)
  r=dict(app=n,source=matches(f)['output'],errors=errors)
  def snap(k):
   p.wait_for_timeout(470)
   r[k]=dict(sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75)),values=readall(p,n),pose=angles(p,n),sent=locate(p,n,'log').text_content().count('Send 54.'))
  if cfg[n].get('noChat'):
   assert not show(p,n,'chat').is_visible()
   snap('before')
   r['unavailable']=True
  else:
   for k,t in zip(fields,['Gold 39. ','Leaf 42. ','Send 54.']):insert(p,n,k,t)
   snap('before');click(p,n,'send');snap('sent')
   insert(p,n,'chat','Draft 67.');snap('draft')
   for key,cmd in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
    p.keyboard.press(cmd);snap(key)
   p.close();p=tab();p.wait_for_timeout(760);show(p,n,'chat');snap('reopen')
  path.write_text(json.dumps(r))
  print(f.parent.parent.name,n,r.get('unavailable') or [r[k]['values'][2] for k in steps],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  for base in [root]:
   for f in sorted((base/'outputs').glob('*.html')):
    if sys.argv[1] not in f.stem or f.stem not in read(base/'selectors.json'):continue
    run(b,f)
  b.close()

