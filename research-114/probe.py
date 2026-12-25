from common import *
def coordinates(p):
 p.wait_for_timeout(130)
 nums=p.locator("input[type=number]:visible").evaluate_all("es=>es.map(e=>Number(e.value))")
 if len(nums)==6:return [nums[i:i+2] for i in [0,2,4]]
 text=p.locator('body').inner_text().lower().replace('−','-')
 rows=[]
 for label in ['workbench','kiln','shel(?:ving(?: unit)?|ves|f)']:
  starts=list(re.finditer(r'\b'+label+r'\b',text))
  assert starts,text[:90]
  values=[]
  for start in starts:
   if text[start.end():].startswith(' selected.'):continue
   sub=text[start.end():][:95]
   sub=re.split(r'\b(?:workbench|kiln|shelving)\b',sub)[0]
   nums=re.findall(r'[-+]?\d+(?:\.\d+)?',sub)
   axes=re.findall(r'\b[xz]\s*[:=]?\s*([-+]?\d+(?:\.\d+)?)',sub)
   if len(axes)>=2:nums=axes
   if len(nums)>=2:
    values.append([float(n) for n in nums[:2]])
    if 'x' in sub and 'z' in sub:break
  assert values,(label,text[:200])
  rows.append(values[-1])
 return rows
def move(p,x,y,dx=47,dy=17):
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+dx,y+dy,steps=7)
def isolated(a,b):return [i for i in range(3) if a[i]!=b[i]]==[1]
def key(p,combo):
 p.keyboard.press(combo)
 return coordinates(p)
def setup(tab):
 p=tab()
 p.wait_for_timeout(480)
 return p
def evaluate(tab,f,r,x,y):
 p=setup(tab)
 a=r['initial']=coordinates(p)
 move(p,x,y)
 r['preview']=coordinates(p)
 p.mouse.up()
 b=r['committed']=coordinates(p)
 r['drag']=isolated(a,b)
 if not r['drag']:return
 r['undo']=key(p,'Control+z')==a
 r['redo']=r['undo'] and key(p,'Control+Shift+z')==b
 if r['redo']:assert key(p,'Control+z')==a
 else:
  p.close()
  p=setup(tab)
  if coordinates(p)!=a:
   p.evaluate("localStorage.clear();sessionStorage.clear()")
   p.reload()
   p.wait_for_timeout(580)
 assert coordinates(p)==a
 move(p,x,y,-33,18)
 r['cancelPreview']=coordinates(p)
 p.keyboard.press('Escape')
 p.mouse.move(x-46,y+27)
 p.mouse.up()
 r['escaped']=coordinates(p)
 r['escape']=isolated(a,r['cancelPreview']) and r['escaped']==a
 r['branch']=r['escape'] and r['redo'] and key(p,'Control+Shift+z')==b
 if r['branch']:assert key(p,'Control+z')==a
def interrupt(tab,f,r,x,y,mode):
 p=setup(tab)
 a=r['initial']=coordinates(p)
 if mode=='blur':
  move(p,x,y)
  r['preview']=coordinates(p)
  p.evaluate("window.dispatchEvent(new Event('blur'))")
  p.mouse.move(x+60,y+30)
  p.mouse.up()
 if mode=='touch':
  client=p.context.new_cdp_session(p)
  def touch(k,X,Y):
   client.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=[] if k=='Cancel' else [dict(x=X,y=Y,id=1)]))
  touch('Start',x,y)
  for i in range(1,7):touch('Move',x+i*8,y+i*3)
  r['preview']=coordinates(p)
  touch('Cancel',x,y)
 r['after']=coordinates(p)
 r['active']=isolated(a,r['preview'])
 r['safe']=r['active'] and r['after']==a
def textcase(tab,f,r,x,y):
 p=setup(tab)
 a=coordinates(p)
 move(p,x,y)
 p.mouse.up()
 b=coordinates(p)
 assert isolated(a,b)
 t=p.locator('input:not([type]),input[type=text],textarea,[contenteditable=true]').first
 if not t.is_visible():p.get_by_role('button',name=re.compile('edit|rename',re.I)).first.click()
 t.focus()
 t.press('Control+End')
 def val():return t.evaluate("e=>e.value??e.innerText")
 start=val()
 p.keyboard.insert_text(' Kiwi')
 assert val()==start+' Kiwi'
 r['undo']=key(p,'Control+z')==b and val()==start
 r['redo']=key(p,'Control+Shift+z')==b and val()==start+' Kiwi'
def points(f):
 pts=read(f.with_suffix('.1280'))['points'][0]
 if Path('points.json').exists():pts=read(Path('points.json')).get(f.stem,pts)
 return pts[:2]
def execute(f,mode,b):
 dest=f.with_suffix('.'+mode)
 if dest.exists():return
 matches(f)
 with application(b,f,1280) as (tab,errors):
  r=dict(errors=errors)
  try:
   x,y=points(f)
   if mode=='drag':evaluate(tab,f,r,x,y)
   if mode in ('touch','blur'):interrupt(tab,f,r,x,y,mode)
   if mode=='text':textcase(tab,f,r,x,y)
  except Exception as e:r['issue']=repr(e)[:135]
  print(f.stem,mode,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
  dest.write_text(json.dumps(r))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in out.glob('stage*.html'):
   if f.with_suffix('.1280').exists():
    for mode in sys.argv[1:]:execute(f,mode,b)
  b.close()

