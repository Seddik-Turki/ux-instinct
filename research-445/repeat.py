from interact import *
cases=['scoped','transition']
methods={'click':'Click Send','enter':'Press Enter','remote':'Other tab sends','later':'New draft in original tab'}
name='sunyard'
def test(b,case,method):
 d=base/name;f=d/(case+'.html')
 path=d/(case+'-'+method+'.json')
 if path.exists():return
 r=dict(source=sha(f.read_bytes()),case=case,method=method,steps={})
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.wait_for_timeout(810);return p
  def type_end(p,s):
   t=controls(p,name)[1];t.click();t.press('Control+End');p.keyboard.insert_text(s);p.wait_for_timeout(380)
  def snap(p,k):
   p.wait_for_timeout(500)
   _,t,btn,log=controls(p,name)
   r['steps'][k]=dict(value=val(t),count=log.text_content().count('Probe 28'),send=btn.is_enabled(),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76)))
  a=visit();type_end(a,'Probe 28');snap(a,'typed')
  if method in ['click','enter']:a.close()
  p=visit();snap(p,'restore')
  assert val(controls(p,name)[1])=='Probe 28'
  if method=='enter':controls(p,name)[1].press('Enter')
  else:controls(p,name)[2].click()
  snap(p,'sent')
  if method in ['remote','later']:
   if method=='later':type_end(p,'Fresh 33');snap(p,'other')
   a.bring_to_front();snap(a,'return')
   p.close();p=a
  if method!='later':
   type_end(p,'Next 91');snap(p,'typedAgain')
   for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
    p.keyboard.press(key);snap(p,k)
  p.close();snap(visit(),'reopen')
 assert not errors
 path.write_text(json.dumps(r,indent=2))
 print(case,method,[v['value'] for v in r['steps'].values()],flush=True)
if __name__=='__main__':
 with browser() as b:
  for m in methods:
   for key in cases:test(b,key,m)
