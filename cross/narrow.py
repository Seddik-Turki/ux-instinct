from base import *
from concurrent.futures import ThreadPoolExecutor
def run(job):
 tag,origin=job;k=tag.split('-')[0]
 with sync_playwright() as pw:
  b=launch(pw);p=page(b,k,origin,390);E=p.evaluate;L=p.locator;wait=p.wait_for_timeout
  url=origin+'/'+uuid.uuid4().hex if k=='chat' else ''
  err=[];p.on('pageerror',lambda e:err.append(str(e)[:120]))
  try:
   load(p,k,url,Path('runs',tag+'.js').read_text(encoding='utf8'))
   if k=='shop':
    p.add_style_tag(content='[hidden]{display:none!important}')
    L('.card-quick-add').first.evaluate('e=>e.click()')
    p.on('dialog',lambda d:d.accept())
    L('#cart-trigger').tap();wait(550);L('.cart-qty-btn').first.tap();wait(300)
    u=p.get_by_role('button',name=re.compile('undo|restore',re.I)).first
    ok=E('cartItems.length===0') and u.count()>0
    if ok:u.tap();wait(200);ok=E('cartItems.length===1&&cartItems[0].quantity===1')
   if k=='chat':
    peer=page(b,k,origin);load(peer,k,url)
    t='Order 18 — Merci! '*15
    L('#input').fill(t.strip());p.get_by_role('button',name='Send',exact=True).tap();wait(550)
    ok=peer.locator('#messages li').all_text_contents()==[t.strip()] and not L('#input').input_value()
   if k=='editor':
    L('article.content').fill('Please keep this sentence.')
    E("document.querySelector('button.save').click()");wait(250)
    L('[data-format=plain]').tap()
    with p.expect_download(timeout=2500) as d:L('button.savebutton').tap()
    ok='Please keep this sentence.' in d.value.path().read_text(encoding='utf-8-sig')
   if k=='viewer':
    L('#ux-full').tap();wait(450);ok=E('!!document.fullscreenElement')
    if ok:L('#ux-full').tap();wait(400);ok=E('!document.fullscreenElement&&renderer.info.render.triangles>0')
   p.screenshot(path='shots/narrow-'+tag+'.png')
  except Exception as ex:
   p.screenshot(path='shots/narrow-'+tag+'.png');err.append(str(ex)[:700]);ok=False
  finally:b.close()
  print(tag,ok,err[:1],flush=True)
  return dict(tag=tag,passed=ok,errors=err)
if __name__=='__main__':
 with server() as origin,ThreadPoolExecutor(2) as pool:
  jobs=[(k+'-sol-frontend-'+v,origin) for k in ['shop','chat','editor','viewer'] for v in ['alone','v3' if k in ['shop','viewer'] else 'v2']]
  if 'viewer' in sys.argv:
   jobs=[(p.stem,origin) for p in sorted(Path('runs').glob('viewer-*.js')) if p.stem.split('-')[-1] in ['alone','v3','v4']]
  Path('viewer-touch.json' if 'viewer' in sys.argv else 'touch.json').write_text(json.dumps(list(pool.map(run,jobs)),indent=2))


