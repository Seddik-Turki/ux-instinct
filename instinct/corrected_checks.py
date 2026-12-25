from pathlib import Path as P
import json,hashlib,re,sys,time,traceback
from playwright.sync_api import sync_playwright
from concurrent.futures import ThreadPoolExecutor
def pagecode(uid):
 data=P('runs',uid+'.html').read_bytes()
 assert hashlib.sha256(data).hexdigest()==json.loads(P('runs',uid+'.json').read_text())['sha']
 doc=data.decode()
 head="""<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; connect-src 'none'; form-action 'none'; base-uri 'none'"><script>"""+P('runtime.js').read_text(encoding='utf-8-sig')+'</script>'
 tag=re.search(r'<head(?:\s[^>]*)?>',doc,re.I)
 if tag:return doc[:tag.end()]+head+doc[tag.end():]
 return '<!doctype html>'+head+re.sub(r'<!doctype html>','',doc,flags=re.I)
def trial(b,uid):
 ctx=b.new_context(viewport=dict(width=1350,height=900),service_workers='block')
 code=pagecode(uid)
 ctx.route('**/*',lambda r:r.fulfill(body=code,content_type='text/html; charset=utf-8') if r.request.url.startswith('https://trial.invalid/') and r.request.resource_type=='document' else r.abort())
 p=ctx.new_page();p.set_default_timeout(1200);p.set_default_navigation_timeout(7000)
 errors=[];checks={};notes=[];dialogs=[]
 def dismiss(d):
  if d.type=='beforeunload':d.accept();return
  dialogs.append(d.message[:90]);d.dismiss()
 p.on('dialog',dismiss);p.on('pageerror',lambda e:errors.append(str(e)[:120]))
 L=p.locator;E=p.evaluate;key=p.keyboard.press;wait=p.wait_for_timeout
 def go():
  p.goto('https://trial.invalid/',wait_until='domcontentloaded');wait(260)
 def reset():
  E('localStorage.clear();sessionStorage.clear()');go()
 def first(s):return L(s+':visible').first
 def tap(s):
  a=first(s) if isinstance(s,str) else s
  if not a.count() or not a.is_enabled():return False
  try:a.click(timeout=3300);wait(140);return True
  except Exception as e:notes.append('tap '+str(e)[:430]);return False
 def ck(name,v):checks[name]=bool(v)
 def val(el):return el.evaluate("e=>e.value??e.innerText") if el.count() else ''
 def field():
  f=first('[data-body]')
  if f.count():return f
  return L('textarea:visible,[contenteditable=true]:visible').last
 def put(text):
  f=field();f.fill(text);f.focus()
 def entries(kind):return E('k=>__bench.log.filter(x=>x.op===k)',kind)
 def record(attr,n=0):
  loc=L(f'[{attr}]:visible')
  return loc.nth(n).get_attribute(attr) if loc.count()>n else None
 def change(attr,x):return tap(f'[{attr}="{x}"]')
 def attempt(fn):
  try:fn()
  except Exception as e:notes.append(fn.__name__+' '+str(e)[:115])
 def openwork(attr):
  loc=L('['+attr+']:visible')
  if loc.count()<2:
   if attr=='data-article':loc=L('button:visible,a:visible,li:visible').filter(has_text='The night ferry to Palermo')
   elif attr=='data-thread':loc=L('button:visible,a:visible,li:visible').filter(has_text='Mira Chen')
  if not loc.count():raise ValueError('No opener '+attr)
  ids=[record(attr,i) for i in range(2)]
  tap(loc.first)
  if not field().count() and attr=='data-article':tap(p.get_by_role('button',name=re.compile('^edit',re.I)).first)
  return ids
 def switch(attr,x):
  if not first(f'[{attr}="{x}"]').count():
   tap(p.get_by_role('button',name=re.compile('back|library|articles|inbox',re.I)).first)
  return change(attr,x)
 def desk():
  a,z=openwork('data-thread')
  put('Draft 174')
  moved=switch('data-thread',z)
  ck('Isolate conversations',moved and field().count() and 'Draft 174' not in val(field()))
  ck('Restore draft',moved and switch('data-thread',a) and val(field())=='Draft 174')
  put('Ping 86');key('Enter');wait(550)
  ck('Enter sends once',sum(x['args'][2]=='Ping 86' and x['state']=='ok' for x in entries('post'))==1)
  n=len(entries('post'));put('Line');key('Shift+Enter');wait(120)
  ck('Shift Enter adds newline','\n' in val(field()) and len(entries('post'))==n)
  n=len(entries('post'));put('   ');key('Enter');wait(150)
  ck('Reject blank',len(entries('post'))==n)
  put('文');field().evaluate("""e=>e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:229,isComposing:true,cancelable:true,bubbles:true}))""");wait(120)
  ck('Composition safe',val(field())=='文' and len(entries('post'))==n)
 def desk2():
  reset();openwork('data-thread');E('__bench.fail()')
  put('Retry 44');tap('[data-send]');wait(550)
  ck('Failed reply retained',any(x['state']=='failed' for x in entries('post')) and 'Retry 44' in val(field()))
  reset();openwork('data-thread');E('__bench.slow(950)')
  put('Outgoing');tap('[data-send]')
  pending=any(x['state']=='pending' for x in entries('post'))
  if field().is_editable():put('Newer text')
  wait(1100)
  ck('Newer draft survives send',pending and val(field())=='Newer text')
 def press():
  a,z=openwork('data-article')
  put('Unsent revision 617');wait(160);n=len(dialogs)
  moved=switch('data-article',z);protected=len(dialogs)>n or L('dialog:visible,[role=dialog]:visible').count()
  isolated=moved and field().count() and 'Unsent revision' not in val(field())
  ck('Isolate articles',isolated)
  ck('Protect unsaved revision',protected or isolated and switch('data-article',a) and 'Unsent revision 617' in val(field()))
 def press2():
  reset();a,_=openwork('data-article')
  put('Key save 42')
  E("""window.addEventListener('keydown',e=>{if(e.ctrlKey&&e.key==='s')window.testSaveEvent=e},true)""")
  key('Control+s');wait(650)
  ck('Intercept Ctrl S',E('window.testSaveEvent?.defaultPrevented'))
  ck('Shortcut commits body',E('window.testSaveEvent?.defaultPrevented') and any(x['state']=='ok' and x['args'][0]==a and 'Key save 42' in str(x['args'][1]) for x in entries('save')))
  put('Before');key('End');key('x');key('Control+z');wait(120)
  ck('Native undo works',val(field()).strip()=='Before')
 def press3():
  reset();a,_=openwork('data-article')
  E('__bench.fail()');put('Work preserved');tap('[data-save]');wait(590)
  ck('Failed save keeps text',any(x['state']=='failed' for x in entries('save')) and 'Work preserved' in val(field()))
  reset();a,_=openwork('data-article');E('__bench.slow(950)');put('First draft');tap('[data-save]')
  pending=any(x['state']=='pending' for x in entries('save'))
  if field().is_editable():put('Later draft')
  wait(1100);ck('Type through pending save',pending and 'Later draft' in val(field()))
  E('__bench.slow(250)');tap('[data-save]');wait(650)
  ck('Save latest revision',any(x['state']=='ok' and x['args'][0]==a and 'Later draft' in str(x['args'][1]) for x in entries('save')))

 def query(q):
  s=first('[data-search]');s.fill(q);wait(400);return s
 def orders():
  s=query('Juniper')
  ck('Filter matches',record('data-pick')=='OR-1041' and L('[data-pick]:visible').count()==1)
  ck('URL stores query','juniper' in p.url.lower())
  p.reload(wait_until='domcontentloaded');wait(350)
  ck('Reload restores query',val(first('[data-search]'))=='Juniper' and L('[data-pick]:visible').count()==1)
  query('Juniper').focus();key('Escape');wait(420)
  ck('Escape clears query',not val(first('[data-search]')) and L('[data-pick]:visible').count()>1)
 def orders2():
  reset()
  def picked(i):
   x=first(f'[data-pick="{i}"]')
   return x.count() and x.evaluate("e=>e.checked||e.getAttribute('aria-checked')==='true'||e.getAttribute('aria-pressed')==='true'")
  i=record('data-pick',1);change('data-pick',i);was=picked(i)
  query('no-match-688');gone=not first(f'[data-pick="{i}"]').count();query('')
  ck('Search forgets hidden picks',was and gone and first(f'[data-pick="{i}"]').count() and not picked(i))
  reset();i=record('data-pick');change('data-pick',i);was=picked(i)
  tap('[data-next]');away=record('data-pick')!=i
  back=L('[data-prev]:visible,[data-previous]:visible').first
  if not back.count():back=p.get_by_role('button',name=re.compile('prev|back|earlier|‹|←|^1$|^<$',re.I)).first
  tap(back)
  ck('Page forgets hidden picks',was and away and i==record('data-pick') and not picked(i))
 def orders3():
  reset();query('Juniper');url=p.url;n=E('history.length')
  opened=tap('[data-open]');wait(230)
  pushed=opened and E('history.length')>n
  ck('Details add history entry',pushed)
  returned=False
  if pushed:
   p.go_back(wait_until='domcontentloaded');wait(350)
   returned=p.url==url and val(first('[data-search]'))=='Juniper' and record('data-pick')=='OR-1041' and not L('dialog[open],[aria-modal=true]:visible').count()
  ck('Back restores filtered list',returned)
 def viewcart():
  if not first('[data-plus]').count():tap('[data-cart]')
  return record('data-plus')
 def add():
  if not first('[data-add]').count():tap('[data-product]')
  i=record('data-add');tap('[data-add]')
  if not first('[data-plus]').count() and L('dialog[open],[aria-modal=true]:visible').count():key('Escape');wait(220)
  return i,viewcart()
 def quantity(i):
  s=first(f'[data-plus="{i}"]')
  if not s.count():return None
  return s.evaluate("""e=>{for(let n=e.parentElement;n;n=n.parentElement){
  let f=n.querySelector('input[type=number],input[inputmode=numeric],select')
  if(f&&/^\\d+$/.test(f.value))return Number(f.value)
  let w=document.createTreeWalker(n,NodeFilter.SHOW_TEXT)
  while(w.nextNode()){let m=w.currentNode.nodeValue.trim().match(/^(?:qty\\s*:?\\s*)?(\\d+)$/i);if(m)return +m[1]}
  if(n.querySelector('[data-minus]')){let m=n.innerText.match(/(?:−|-)\\s*(\\d+)\\s*\\+/);if(m)return +m[1]}
  }return null}""")
 def shop():
  i,j=add();ck('Add reaches cart',i and i==j)
  s=first('[data-plus]');s.focus();key('Enter');wait(250)
  n=quantity(i);notes.append('qty '+str(n))
  ck('Increase keeps focus',n==2 and E('id=>document.activeElement.dataset.plus===id',i))
  p.reload(wait_until='domcontentloaded');wait(260)
  ck('Cart survives reload',i and viewcart()==i)
  ck('Quantity survives reload',n==2 and quantity(i)==2)
 def shop2():
  reset();i,j=add();tap('[data-plus]');n=quantity(i)
  tap('[data-remove]');wait(150)
  removed=not first(f'[data-plus="{i}"]').count()
  u=p.get_by_role('button',name=re.compile('undo|restore',re.I)).first
  ok=removed and tap(u) and viewcart()==i
  ck('Undo removal',ok);ck('Restore exact units',ok and n==2 and quantity(i)==2)
 def shop3():
  reset();i,j=add()
  if not i or i!=j:return
  tap('[data-minus]');wait(200)
  ck('Lower quantity bounded',not first('[data-plus]').count() or quantity(i) in [0,1])
  if not first('[data-plus]').count():reset();add()
  key('Escape');wait(350)
  ck('Escape restores cart opener',not first('[data-plus]').count() and E("document.activeElement.matches('[data-cart]')"))
 k=re.sub(r'\d+$','',uid)
 try:
  go()
  for fn in dict(desk=[desk,desk2],press=[press,press2,press3],orders=[orders,orders2,orders3],shop=[shop,shop2,shop3])[k]:attempt(fn)
  return dict(id=uid,checks=checks,notes=notes,errors=errors,dialogs=dialogs,browser=b.version,sha=hashlib.sha256(P('runs',uid+'.html').read_bytes()).hexdigest())
 finally:ctx.close()
def batch(ids,out):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for uid in ids:
   try:
    r=trial(b,uid)
    (out/(uid+'.json')).write_text(json.dumps(r,indent=2))
    if len(r['checks'])<8 or r['errors']:print(uid,len(r['checks']),r['errors'][:1],r['notes'][:2],flush=True)
   except Exception as e:print('ERROR',uid,str(e)[:150],flush=True)
  b.close()
if __name__=='__main__':
 folder=P(sys.argv[1]);folder.mkdir(exist_ok=True)
 while True:
  allids=sorted(p.stem for p in P('runs').glob('*.json'))
  ids=[i for i in allids if not (folder/(i+'.json')).exists()]
  if ids and (len(ids)>=4 or len(allids)==48):
   with ThreadPoolExecutor(4) as pool:list(pool.map(lambda s:batch(s,folder),[ids[j::4] for j in range(4)]))
   print(folder,len(list(folder.glob('*.json'))),flush=True)
  if len(allids)==48:break
  time.sleep(6)


