from later import *
one='Cedar 418'
two='Willow 792'
three='Pine 315'
def pick(p,k):return p.locator(config[k]).first
def room(p,label):
 p.locator(config['room']).filter(has_text=re.compile(label,re.I)).first.click()
 p.wait_for_timeout(260)
def snap(p):
 s=pick(p,'log').inner_text()
 return dict(draft=field(p).input_value(),count=s.count(one),other=s.count(two),unfinished=s.count('みなと'),confirmed=s.count('港'))
def start(tab):
 p=tab()
 room(p,'Studio')
 return p
def draft(p,v):
 field(p).fill(v)
 p.wait_for_timeout(540)
def send(p):
 b=pick(p,'send')
 if not b.is_enabled():return False
 b.click()
 p.wait_for_timeout(440)
 return True
def keys(tab,r):
 p=start(tab)
 draft(p,one)
 x=field(p)
 x.press('Shift+Enter')
 p.wait_for_timeout(200)
 r['line']=x.input_value()==one+'\n' and snap(p)['count']==0
 draft(p,two)
 x.press('Enter')
 p.wait_for_timeout(500)
 r['enter']=snap(p)['other']==1 and not x.input_value()
 for _ in range(2):
  draft(p,one)
  assert send(p)
 r['after']=snap(p)
 r['repeat']=r['after']['count']==2
def offline(tab,r):
 p=start(tab)
 def switch():
  b=pick(p,'toggle')
  b.click()
  p.wait_for_timeout(700)
  return b.evaluate('e=>[e.innerText,e.getAttribute("aria-checked"),e.getAttribute("aria-pressed"),e.checked]') 
 r['off']=switch()
 draft(p,one)
 r['submitted']=send(p)
 r['pending']=snap(p)
 draft(p,two)
 room(p,'Booth')
 draft(p,three)
 room(p,'Studio')
 r['on']=switch()
 switch()
 r['again']=switch()
 r['live']=snap(p)
 room(p,'Booth')
 r['boothLive']=snap(p)
 p.close()
 q=tab()
 r['pairs']=saved(q)
 for name in ['Studio','Booth']:
  room(q,name)
  r[name]=snap(q)
 a,b=r['Studio'],r['Booth']
 r['once']=r['submitted'] and a['count']==1 and b['count']==0
 r['newer']=a['draft']==two and not a['other']
 r['isolated']=b['draft']==three and not b['other']
def shared(tab,r):
 a=start(tab)
 draft(a,one)
 b=start(tab)
 r['shared']=field(b).input_value()==one
 if not r['shared']:return
 assert send(b)
 room(b,'Booth')
 draft(b,two)
 assert send(b)
 b.close()
 a.bring_to_front()
 a.wait_for_timeout(320)
 r['stale']=field(a).input_value()==one
 if r['stale']:r['attempt']=send(a)
 a.close()
 p=start(tab)
 r['studio']=snap(p)
 room(p,'Booth')
 r['booth']=snap(p)
 r['oneCopy']=r['studio']['count']==1 and not r['studio']['draft']
 r['crossRoom']=r['booth']['other']==1 and not r['booth']['count']
def ime(tab,r):
 a=start(tab)
 b=start(tab)
 x=field(a)
 a.bring_to_front()
 x.focus()
 x.evaluate("""e=>{window.trace=[];for(const n of ['input','compositionend'])e.addEventListener(n,v=>trace.push([n,v.isTrusted,v.isComposing]))}""")
 c=a.context.new_cdp_session(a)
 c.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
 a.wait_for_timeout(650)
 trace=a.evaluate('trace')
 assert ['input',True,True] in trace and not any(t[0]=='compositionend' for t in trace)
 r['stored']=any('みなと' in v for k,v in saved(a))
 r['visible']=field(b).input_value()
 btn=pick(b,'send')
 r['secondSend']=r['visible']=='みなと' and btn.is_enabled()
 if r['secondSend']:btn.evaluate('e=>e.click()')
 a.wait_for_timeout(360)
 c.send('Input.insertText',dict(text='港'))
 a.wait_for_timeout(600)
 r['live']=snap(a)
 b.close()
 a.close()
 q=start(tab)
 r['returned']=snap(q)
 r['private']=not r['stored'] and not r['visible'] and not r['returned']['unfinished']
 r['confirmed']=r['returned']['draft']=='港' and not r['returned']['confirmed']

def run_cases():
 global config
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for k,m,arm in plan:
   f=out/f'{k}-{m.split("-")[-1]}-{arm}.html'
   selectors=read(root/'selectors.json')
   if f.stem not in selectors:continue
   config=selectors[f.stem]
   matches(f)
   for case in [keys,offline,shared,ime]:
    dest=f.with_suffix('.'+case.__name__)
    if dest.exists():continue
    with application(browser,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:case(tab,r)
     except Exception as e:r['review']=str(e)[:140] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(f.stem,case.__name__,{k:v for k,v in r.items() if type(v)==bool or k in ['review','errors']},flush=True)
  browser.close()
if __name__=='__main__':run_cases()
