from check import *
folder=root/'actions';folder.mkdir(exist_ok=True)
scenarios={
 'grip':('Door · Interrupt drag',dict(start='Start',hold='Hold door',escape='Escape',late='Move again',up='Release',reopen='Reopen')),
 'keys':('Door · Keyboard',dict(start='Start',move='Drag and release',step='Right arrow',hold='Hold Right',undo='Undo',redo='Redo',reopen='Reopen')),
 'draft':('Chat · Send after closing',dict(start='Type first draft',returning='Reopen',ready='Prepare Send',sent='Click Send',next='Type second draft',undo='Undo',again='Undo again',redo='Redo',reopen='Reopen again'))}
one='Cue 48';two='Look 71'
def run_case(b,n,mode):
 f=out/(n+'.html');path=folder/f'{n}.{mode}.json'
 if path.exists():return
 spec=grips[n]['first']
 r=dict(source=matches(f)['output'],app=n,mode=mode,spec=spec)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.set_default_timeout(5800);p.bring_to_front();p.wait_for_timeout(840)
   if mode=='draft':show(p,n,'chat').wait_for(state='visible')
   else:ready(p,n)
   p.evaluate("""()=>{window.steps462=[];for(const k of ['pointerdown','pointerup','pointermove','keydown','keyup'])window.addEventListener(k,e=>steps462.push([k,e.isTrusted,e.key,e.repeat,e.buttons,e.clientX,e.clientY]),true)}""")
   return p
  def snap(k):
   p.wait_for_timeout(510)
   d=r[k]=dict(angle=angles(p,n),focus=p.evaluate('document.activeElement.tagName'))
   if mode=='draft':
    d['text']=val(locate(p,n,'chat'))
    log=locate(p,n,'log')
    d['sent']=log.inner_text().count(one) if log.count() else 0
   d['image']=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=77))
  try:
   p=visit()
   if mode=='draft':
    insert(p,n,'chat',one);snap('start');p.close();p=visit();snap('returning')
    if r['returning']['text']=='':insert(p,n,'chat',one)
    snap('ready')
    if not locate(p,n,'send').is_disabled():click(p,n,'send')
    else:r['disabled']=True
    snap('sent')
    t=show(p,n,'chat');t.click();t.press('End');p.keyboard.insert_text(two);snap('next')
    for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
     p.keyboard.press(key);snap(k)
   else:
    snap('start');gesture(p,spec,mode=='keys')
    if mode=='grip':
     snap('hold');p.keyboard.press('Escape');snap('escape')
     x,y,dx,dy=spec;p.mouse.move(x+dx+5,y+dy);snap('late');p.mouse.up();snap('up')
    else:
     snap('move');p.keyboard.press('ArrowRight');snap('step')
     for i in range(4):p.keyboard.down('ArrowRight');p.wait_for_timeout(65)
     p.keyboard.up('ArrowRight');snap('hold')
     p.keyboard.press('Control+z');snap('undo');p.keyboard.press('Control+Shift+z');snap('redo')
   r['events']=p.evaluate('window.steps462');p.close();p=visit();snap('reopen')
   assert not errors,errors
  except Exception as e:r['issue']=str(e)[:440] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,mode,r.get('issue') or [r[k]['text' if mode=='draft' else 'angle'] for k in scenarios[mode][1]],flush=True)
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{m}.{k}">{desc}</option>' for k,desc in seq.items())+'</optgroup>' for m,(title,seq) in scenarios.items())
def pair(f,broken):
 pics={}
 for m,(_,seq) in scenarios.items():
  path=folder/f'{f.stem}.{m}.json';r=trace462(path)
  assert reviewed462(r) and r['source']==matches(f)['output'] and r['spec']==grips[f.stem]['first']
  for k in seq:
   img=path.with_suffix('.'+k+'.jpg')
   v=r[k];assert v['image']==sha(img.read_bytes())
   text='Draft · '+(v['text'] or 'empty')+' | Sent ×'+str(v['sent']) if m=='draft' else f'Left · {v["angle"][0]:g}° | Right · {v["angle"][1]:g}°'
   pics[m+'.'+k]=img,text
 return pics
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in scenarios:run_case(b,n,m)
