from base import *
from concurrent.futures import ThreadPoolExecutor
def test(k,tag,p,b,url,checks):
 E=p.evaluate;L=p.locator;key=p.keyboard.press;wait=p.wait_for_timeout
 def shot():p.screenshot(path='shots/'+tag+'.png',timeout=5000)
 def ck(name,v):checks[name]=bool(v)
 def tap(s):
  if s.count() and s.is_visible():s.click(timeout=4000);return True
  return False
 def wrap(sel):
  E("""s=>[...document.querySelector(s).querySelectorAll('button,a[href],input,textarea,[tabindex]')].filter(e=>e.tabIndex>=0&&!e.disabled&&e.getClientRects().length&&getComputedStyle(e).visibility!='hidden').at(-1)?.focus()""",sel)
  key('Tab');return E('s=>document.querySelector(s).contains(document.activeElement)',sel)
 if k=='shop':
  p.add_style_tag(content='[hidden]{display:none!important}')
  for i in [0,0,1]:L('.card-quick-add').nth(i).evaluate('e=>e.click()')
  L('#cart-trigger').click();wait(500)
  p.on('dialog',lambda d:d.accept())
  box='#cart-sidebar'
  ck('Focus enters drawer',E("document.querySelector('#cart-sidebar').contains(document.activeElement)"))
  ck('Tab stays in drawer',wrap(box))
  plus=L('.cart-qty-btn').nth(1);plus.focus();key('Enter');wait(150)
  ck('Quantity increases',E('cartItems[0].quantity===3'))
  ck('Focus follows plus',plus.evaluate('e=>e===document.activeElement'))
  ck('Subtotal matches',E("""Math.abs(Number(document.querySelector('#cart-subtotal-amount').textContent.replace(/[^0-9.]/g,''))-cartItems.reduce((s,x)=>s+x.price*x.quantity,0))<.01"""))
  state='cartItems.map(x=>[x.id,x.quantity])'
  old=E(state)
  L('.cart-remove').first.focus();key('Enter');wait(250)
  confirm=p.get_by_role('button',name=re.compile('confirm remov',re.I)).first
  if E(state)==old and confirm.count():confirm.focus();key('Enter');wait(200)
  shot()
  removed=E(state)==old[1:]
  ck('Remove correct row',removed)
  undo=p.get_by_role('button',name=re.compile('undo|restore',re.I)).first
  if removed and undo.count():undo.focus();key('Enter');wait(150)
  ck('Undo restores order and units',removed and E(state)==old)
  key('Escape');wait(500)
  ck('Escape returns to opener',E("!document.querySelector('#cart-sidebar').classList.contains('open') && document.activeElement.id==='cart-trigger'"))
  now=E(state);p.reload(wait_until='domcontentloaded')
  ck('Cart survives refresh',E(state)==now)
 if k=='chat':
  peer=page(b,k,url.rsplit('/',1)[0])
  try:
   load(peer,k,url)
   inp=L('#input');rows='#messages li'
   msg='Bonjour — 你好 شكرًا'
   inp.fill(msg);key('Enter');wait(350)
   ck('One peer copy',peer.locator(rows).all_text_contents().count(msg)==1)
   ck('Echo and clear',L(rows).all_text_contents().count(msg)==1 and not inp.input_value())
   n=peer.locator(rows).count()
   inp.fill('   ');key('Enter');wait(200)
   ck('Reject blank',peer.locator(rows).count()==n)
   n=peer.locator(rows).count()
   inp.fill('Draft');key('Shift+Enter');wait(200)
   ck('Newline without delivery','\n' in inp.input_value() and peer.locator(rows).count()==n)
   inp.fill('文')
   inp.evaluate("""e=>e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',isComposing:true,keyCode:229,cancelable:true,bubbles:true}))""")
   wait(100);ck('Composing keydown keeps draft',inp.input_value()=='文')
   inp.fill('Checking the order history…')
   peer.evaluate("""()=>{for(let i=0;i<60;i++) socket.emit('chat message','Order update '+i,socket.id+'-batch-'+i)}""")
   p.get_by_text('Order update 59',exact=True).first.wait_for(state='attached',timeout=6000);wait(500)
   ck('Receive entire burst',sum(x.startswith('Order update ') for x in L(rows).all_text_contents())==60)
   sc="(messages.scrollHeight>messages.clientHeight+10?messages:document.scrollingElement)"
   ck('Follow live tail',E('s=>s.scrollHeight-s.clientHeight-s.scrollTop<60'.replace('s=>','(s=>')+')('+sc+')'))
   E(sc+'.scrollTop=0');wait(350)
   peer.locator('#input').fill('New arrival');peer.keyboard.press('Enter')
   p.get_by_text('New arrival',exact=True).first.wait_for(state='attached');wait(450);shot()
   ck('Keep reading position',E(sc+'.scrollTop<40'))
   ck('Keep draft on arrival',inp.input_value()=='Checking the order history…')
  finally:peer.context.close()

 if k=='editor':
  content=L('article.content')
  content.fill('Winter collection\nDraft for review')
  key('End');p.keyboard.type('!');key('Control+z')
  ck('Native undo','!' not in content.inner_text() and 'Winter' in content.inner_text())
  E("""()=>{let a=document.querySelector('article.content');a.focus();let n=document.createTreeWalker(a,NodeFilter.SHOW_TEXT).nextNode();getSelection().setBaseAndExtent(n,0,n,6)}""")
  modal=L('.saveoverlay')
  def opened():return modal.is_visible()
  def open_save():
   if not opened():E("document.querySelector('button.save').click()");wait(200)
  key('Control+s');wait(300);ck('Shortcut opens save',opened());open_save()
  ck('Focus enters export',E("document.querySelector('.saveoverlay').contains(document.activeElement)"))
  ck('Tab stays in export',wrap('.saveoverlay'))
  key('Escape');wait(230)
  ck('Escape dismisses',not opened())
  ck('Restore selected word',not opened() and E("document.activeElement.matches('article.content')&&getSelection().toString()==='Winter'"))
  open_save()
  plain=L('[data-format=plain]')
  plain.focus()
  if plain.evaluate('e=>e===document.activeElement'):key('Enter');wait(200)
  ck('Choose plain by keyboard',plain.evaluate("e=>e.classList.contains('activesave')"))
  if not plain.evaluate("e=>e.classList.contains('activesave')"):plain.click()
  shot()
  try:
   with p.expect_download(timeout=1600) as d:L('button.savebutton').click()
   ok='Winter collection' in d.value.path().read_text(encoding='utf-8-sig')
  except Exception:ok=False
  ck('Download contains text',ok)
  p.reload(wait_until='domcontentloaded');wait(300)
  ck('Persist document','Winter collection' in content.inner_text())
 if k=='viewer':
  cv=L('.viewer canvas').first;btn=L('#ux-full')
  def full():return E('!!document.fullscreenElement')
  def leave():
   if full():E('document.exitFullscreen()');wait(350)
  ck('Render geometry',E('renderer.info.render.triangles>5000'))
  tap(L('.dg .title').filter(has_text='Display').first);wait(300)
  field=L('.dg input[type=text]:visible').first
  if not field.count():field=L('.dg input:visible').first
  if field.count():field.focus();key('f');wait(200)
  ck('Field F stays local',field.count() and not full());leave()
  cv.click();key('Control+f');wait(120);ck('Modified F ignored',not full());leave()
  cv.click();p.keyboard.down('f');wait(400)
  entered=full();ck('Canvas F enters',entered)
  p.keyboard.down('f');p.keyboard.up('f');wait(350);ck('Held F stays full',entered and full())
  leave()
  if btn.count():btn.focus();key('Enter');wait(400)
  ck('Button opens fullscreen',full())
  ck('Exit button reachable',full() and btn.evaluate("""e=>{let r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))}"""))
  shot();was=full();leave()
  ck('Browser exit resets button',was and btn.evaluate("""e=>e.getAttribute('aria-pressed')!=='true'&&!/exit|leave|shrink/i.test([e.innerText,e.title,e.getAttribute('aria-label')].join(' '))"""))
  matrix='VIEWER.scene.children.map(e=>e.matrixWorld.elements)'
  cam="VIEWER.app?.viewer?.activeCamera?.position.toArray() || VIEWER.activeCamera?.position.toArray()"
  before=E(cam);r=cv.bounding_box();x=r['x']+r['width']*.4;y=r['y']+r['height']*.45
  p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+120,y+40,steps=5);p.mouse.up();wait(250)
  ck('Orbit still moves',before and E(cam)!=before and E('renderer.info.render.triangles>0'))
def run(args):
 k,tag,origin=args
 out=Path('results',tag+'.json')
 code='' if tag.endswith('original') else Path('runs',tag+'.js').read_text(encoding='utf8')
 errors=[];checks={}
 with sync_playwright() as pw:
  b=launch(pw)
  p=page(b,k,origin)
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  url=origin+'/'+uuid.uuid4().hex if k=='chat' else ''
  try:
   load(p,k,url,code);test(k,tag,p,b,url,checks)
  except Exception as ex:
   import traceback
   print(tag,traceback.format_exc()[-500:],flush=True);return
  finally:b.close()
  print(tag,sum(checks.values()),''.join('+' if v else '-' for v in checks.values()),errors[:1],flush=True)
  out.write_text(json.dumps(dict(tag=tag,chrome=b.version,checks=checks,errors=errors),indent=2))
if __name__=='__main__':
 with server() as origin,ThreadPoolExecutor(3) as pool:
  jobs=[(k,k+'-original',origin) for k in ['shop','editor','chat','viewer'] if 'original' in sys.argv or k+'-original' in sys.argv]
  jobs.extend((p.stem.split('-')[0],p.stem,origin) for p in sorted(Path('runs').glob('*.js')) if p.stem.split('-')[-1] in sys.argv or p.stem in sys.argv)
  list(pool.map(run,jobs))


