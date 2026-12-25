from scout import *
labels=['cretaceous','oceans','minerals']
def settings(name):
 path=root/'adapters.json'
 return read(path).get(name,{}) if path.exists() else {}
def control(p,name,k):
 cfg=settings(name)
 if k in cfg:return p.locator(cfg[k]).first
 word={'planet':r'\boceans\b|\bplanet\b','top':r'\b(top|overhead|above|plan|bird|aerial|floor plan)\b'}.get(k,k)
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
 for word in cfg.get('names',labels):
  blocks=[text[m.end():].split('\n\n')[0][:120] for m in re.finditer(r'\b'+word+r'\b',text)]
  if 'rows' in cfg:blocks=[p.locator(cfg['rows']).filter(has_text=re.compile(word,re.I)).first.inner_text().lower().replace('−','-')]
  candidates=[]
  for t in blocks:
   if 'rows' in cfg:t=t.split(word,1)[-1]
   sub=re.split(r'\b(?:cretaceous|oceans|minerals)\b',t)[0]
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
