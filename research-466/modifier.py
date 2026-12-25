from evidence import *
folder=base.parent/'modifiers';folder.mkdir(exist_ok=True)
stops=dict(focus='Click lens',wheel='Wheel inward',pause='Pause',release='Release modifier')
variants={'plain':'Ordinary wheel','ctrl':'Ctrl + wheel'}
def observe(b,n,m):
 f=out/(n+'.html');path=folder/f'{n}.{m}.json'
 if path.exists():return
 x,y=grips[n]['lens'];r=dict(source=matches(f)['output'],app=n,mode=m,point=[x,y])
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(890);ready(p,n)
  p.mouse.click(x,y);p.wait_for_timeout(480)
  p.evaluate("""()=>{window.mod466=[];addEventListener('wheel',e=>{const k=[e.isTrusted,e.ctrlKey,e.deltaY,e.cancelable,e.clientX,e.clientY,e.target.tagName];mod466.push(k);setTimeout(()=>k.push(e.defaultPrevented),0)},{capture:true,passive:true})}""")
  def snap(k):
   p.wait_for_timeout(510)
   r[k]=dict(image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=77)),angles=angles(p,n),page=p.evaluate('[scrollY,innerWidth,devicePixelRatio,visualViewport.scale,document.activeElement.tagName]'))
  snap('focus')
  if m=='ctrl':p.keyboard.down('Control')
  p.mouse.wheel(0,-120);snap('wheel');snap('pause')
  if m=='ctrl':p.keyboard.up('Control')
  snap('release')
  r['events']=p.evaluate('window.mod466')
  r['errors']=errors
 path.write_text(json.dumps(r))
 print(n,m,r['events'],flush=True)
def data(f,m):
 path=folder/f'{f.stem}.{m}.json';r=read(path)
 assert matches(f)['output']==r['source'] and not r['errors']
 e,=r['events']
 assert e[:3]==[True,m=='ctrl',-120] and e[4:6]==r['point'] and len(e)==8
 for k in stops:assert r[k]['image']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
 return r,path
def options():
 return ''.join('<optgroup label="'+label+'">'+''.join(f'<option value="{m}.{k}">{v}</option>' for k,v in stops.items())+'</optgroup>' for m,label in variants.items())
def pair2(f,broken):
 res={}
 for m in variants:
  if not broken:r,path=data(f,m)
  for k in stops:
   name=m+'.'+k
   if broken:res[name]=None,'Unavailable'
   else:
    signal='Ready' if k=='focus' else ('Default prevented' if r['events'][0][-1] else 'Default permitted')
    res[name]=path.with_suffix('.'+k+'.jpg'),signal+' | Left · %g° | Right · %g°'%tuple(r[k]['angles'])
 return res
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in variants:observe(b,n,m)
