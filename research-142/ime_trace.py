from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):continue
  f=out/(name+'.html')
  if f.with_suffix('.trace').exists():continue
  matches(f)
  rows=[]
  for ix in (0,1):
   with application(b,f,1280) as (tab,errors):
    if ix==1 and cfg[name].get('modal'):
     p=tab()
     p.wait_for_timeout(650)
    else:p,a=begin(tab,name,{})
    c=p.context.new_cdp_session(p)
    t=fields(p,name)[ix]
    t.click()
    t.press('Control+Home')
    old=t.input_value()
    t.evaluate("""t=>{window.events=[];for(let name of ['input','compositionstart','compositionend'])t.addEventListener(name,e=>window.events.push([name,e.inputType,e.isComposing]))}""")
    c.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
    p.wait_for_timeout(720)
    r=dict(preedit=t.input_value()=='みなと'+old,private=not any('みなと' in v for _,v in saved(p)))
    c.send('Input.insertText',dict(text='港'))
    p.wait_for_timeout(1300)
    r.update(value=t.input_value()[:6],confirmed=t.input_value()=='港'+old,events=t.evaluate('t=>window.events'),saved=any('港' in v for _,v in saved(p)))
    t.press('Tab')
    if ix==0 and 'save' in cfg[name]:
     interact(p,'save',name)
     r['saved']=any('港' in v for _,v in saved(p))
    p.wait_for_timeout(740)
    p.reload()
    p.wait_for_timeout(750)
    if name=='show1-sol-nudge':interact(p,'home',name)
    if ix==0 and 'edit' in cfg[name]:interact(p,'edit',name)
    r['recovered']=fields(p,name)[ix].input_value()=='港'+old
    rows.append(r)
  f.with_suffix('.trace').write_text(json.dumps(rows,ensure_ascii=False),encoding='utf8')
  print(name,[(r['confirmed'],r['saved'],r['recovered']) for r in rows],flush=True)
 b.close()
