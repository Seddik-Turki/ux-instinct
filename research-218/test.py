from scout import *
labels=['rover','capsule','lander']
def settings(name):
 path=root/'adapters.json'
 return read(path).get(name,{}) if path.exists() else {}
def control(p,name,k):
 cfg=settings(name)
 if k in cfg:return p.locator(cfg[k]).first
 word={'top':r'\b(top|overhead|above|plan|bird|aerial|floor plan)\b'}.get(k,k)
 rx=re.compile(word,re.I)
 for t in [p.get_by_role('button',name=rx),p.get_by_role('tab',name=rx),p.get_by_text(rx)]:
  if t.count():return t.first
 raise ValueError('Missing control '+k)
def coords(p,name):
 p.wait_for_timeout(165)
 cfg=settings(name)
 if 'inputs' not in cfg:
  pos=p.locator('input[aria-label*="position" i]:visible')
  if pos.count()==6:cfg['inputs']='input[aria-label*="position" i]:visible'
  elif p.locator('input[type=number]:visible').count()==6:cfg['inputs']='input[type=number]:visible'
 if 'inputs' in cfg:
  values=p.locator(cfg['inputs']).evaluate_all("es=>es.map(e=>Number(e.value))")
  assert len(values)==6
  return [values[i:i+2] for i in [0,2,4]]
 text=p.locator('body').inner_text().lower().replace('−','-')
 result=[]
 for word in labels:
  blocks=[text[m.end():].split('\n\n')[0][:120] for m in re.finditer(r'\b'+word+r'\b',text)]
  if 'rows' in cfg:blocks=[p.locator(cfg['rows']).filter(has_text=re.compile(word,re.I)).first.inner_text().lower().replace('−','-')]
  candidates=[]
  for t in blocks:
   if 'rows' in cfg:t=t.split(word,1)[-1]
   sub=re.split(r'\b(?:rover|capsule|lander)\b',t)[0]
   axes=re.findall(r'\b[xz]\s*[:=]?\s*([-+]?\d+(?:\.\d+)?)',sub)
   nums=re.findall(r'[-+]?\d+(?:\.\d+)?',sub)
   if len(axes)>=2:
    candidates=[axes[:2]]
    break
   if len(nums)>=2 and '×' not in sub and not re.search(r'\d\s*x\s*\d',sub):candidates.append(nums[:2])
  assert candidates,(word,blocks[:2])
  result.append([float(v) for v in candidates[0]])
 return result
def change(a,b,j):return [i for i in range(3) if a[i]!=b[i]]==[j]
def focus(e):return e.evaluate("e=>document.hasFocus()&&(document.activeElement===e||e.contains(document.activeElement))")
def pick(p,name,k):
 control(p,name,k).click(timeout=4100)
 p.wait_for_timeout(210)
def press(p,name,key):
 p.keyboard.press(key)
 return coords(p,name)
def play(p,name,r,mode):
 pick(p,name,'capsule')
 a=r['start']=coords(p,name)
 p.keyboard.down('ArrowRight')
 first=r['first']=coords(p,name)
 for _ in range(4):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 h=r['hold']=coords(p,name)
 r['focus']=focus(control(p,name,'capsule'))
 r['repeat']=change(a,first,1) and change(first,h,1) and change(a,h,1)
 if mode=='switch':
  canvas=p.locator('canvas:visible').first
  before=sha(canvas.screenshot(timeout=5000))
  from views import camera
  camera(p,name,'back')
  p.wait_for_timeout(850)
  r['camera']=before!=sha(canvas.screenshot(timeout=5000))
 else:r['camera']=True
 pick(p,name,'rover')
 r['selected']=coords(p,name)
 s=r['rover']=press(p,name,'ArrowRight')
 r['moved']=change(h,s,0) and h==r['selected']
 r['undo1']=press(p,name,'Control+z')
 r['undo2']=press(p,name,'Control+z')
 r['redo1']=press(p,name,'Control+Shift+z')
 r['redo2']=press(p,name,'Control+Shift+z')
 r['undo']=r['undo1']==h and r['undo2']==a
 r['redo']=r['redo1']==h and r['redo2']==s
 r['pass']=all(r[k] for k in ['camera','repeat','moved','undo','redo'])
def drag(p,name,r,mode):
 a=r['start']=coords(p,name)
 pt=r['point']=settings(name).get('point') or locate(p)
 assert pt
 x,y=pt[:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 r['preview']=v=coords(p,name)
 r['picked']=change(a,v,1)
 if mode=='escape':p.keyboard.press('Escape')
 if mode=='blur':
  p.evaluate("""()=>{window.blur177=false;window.addEventListener('blur',e=>window.blur177=e.isTrusted,{once:true});let t=document.createElement('iframe');t.style='position:fixed;top:0;left:0;width:1px;height:1px';document.body.append(t);t.contentWindow.focus()}""")
  p.wait_for_timeout(220)
  r['blur']=p.evaluate("window.blur177")
  assert r['blur']
 r['beforeUp']=coords(p,name)
 p.mouse.up()
 r['end']=end=coords(p,name)
 p.mouse.move(x+60,y+30)
 r['after']=coords(p,name)
 if mode=='drag':
  r['undo']=press(p,name,'Control+z')
  r['redo']=press(p,name,'Control+Shift+z')
  r['pass']=change(a,end,1) and end==r['after'] and r['undo']==a and r['redo']==end
 else:r['pass']=r['picked'] and r['beforeUp']==r['end']==r['after']==a
def title(p,name,r):
 pick(p,name,'capsule')
 start=r['start']=coords(p,name)
 t=p.locator('input:not([type]):visible,input[type=text]:visible,textarea:visible,[contenteditable=true]:visible').first
 if not t.count():control(p,name,'edit|rename|title').click()
 t.focus()
 t.press('Control+End')
 p.keyboard.insert_text(' Fine')
 t.press('ArrowLeft')
 t.press('Shift+ArrowLeft')
 p.keyboard.insert_text('X')
 r['name']=t.evaluate("e=>e.value??e.innerText")
 r['caret']=r['name'].endswith(' FiXe') and coords(p,name)==start
 p.keyboard.press('Control+z')
 r['undo']=t.evaluate("e=>e.value??e.innerText")
 r['pass']=r['caret'] and r['undo'].endswith(' Fine') and coords(p,name)==start
def reload_case(tab,p,name,r):
 pick(p,name,'capsule')
 a=r['start']=coords(p,name)
 h=r['moved']=press(p,name,'ArrowRight')
 p.wait_for_timeout(800)
 p.reload()
 p.wait_for_timeout(910)
 r['opened']=coords(p,name)
 r['pass']=change(a,h,1) and h==r['opened']
def test(b,f,modes):
 name=f.stem
 matches(f)
 for mode in modes:
  dst=f.with_suffix('.'+mode)
  if dst.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors)
   try:
    p=tab()
    p.set_default_timeout(4600)
    p.wait_for_timeout(780)
    if mode in ('switch','same'):play(p,name,r,mode)
    elif mode=='title':title(p,name,r)
    elif mode=='reload':reload_case(tab,p,name,r)
    else:drag(p,name,r,mode)
   except Exception as exc:r['issue']=repr(exc)[:240]
   dst.write_text(json.dumps(r))
   print(name,mode,r.get('pass'),r.get('picked'),r.get('issue'),flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if sys.argv[1] in f.stem:test(b,f,sys.argv[2:] or ['switch','same','drag','escape','blur','title','reload'])
  b.close()
