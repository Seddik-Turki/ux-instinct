from narrow import *
css=Path('repair.py').read_text().split('css="""')[1].split('"""')[0]
scan=Path('visual-probe.js').read_text()
old=(folder(524)/'release/ux-instinct/scripts/visual-probe.js').read_text()
with browser() as b:
 p=b.new_page(viewport=dict(width=320,height=640))
 for overflow,left,want in [('hidden',120,'clipped-center'),('clip',-60,'clipped-center'),('hidden',76,'clipped-edge'),('auto',120,''),('scroll',120,''),('visible',120,''),('hidden',170,'')]:
  p.set_content(f'<div style="width:150px;overflow:{overflow}"><button style="width:100px;margin-left:{left}px">Example</button></div>')
  flags=p.evaluate(scan)
  assert [z['kind'] for z in flags]==([want] if want else []),(overflow,left,flags)
 print('7 fixture checks passed')
 p.close()
 for n,_,_,_,f,r in jobs():
  if n!=509 or f.stem not in ['show1-sol-control','show1-sol-nudge']:continue
  with extra.application(b,f,320) as (tab,errors):
   p=tab();p.bring_to_front();p.set_viewport_size(dict(width=320,height=640));p.wait_for_timeout(500)
   assert not any(x['kind']=='clipped-center' for x in p.evaluate(scan))
   p.add_style_tag(content=spacing);p.wait_for_timeout(400)
   before=p.evaluate(scan)
   print(f.stem,'before',before)
   if f.stem=='show1-sol-nudge':
    nav=p.locator('nav.rooms button').last
    for step in range(25):
     p.keyboard.press('Tab')
     if nav.evaluate("e=>e===document.activeElement"):break
    p.wait_for_timeout(500)
    print(step,nav.evaluate("e=>[e===document.activeElement,e.getBoundingClientRect().right,e.parentElement.scrollLeft,e.parentElement.clientWidth,e.parentElement.scrollWidth]"))
    p.screenshot(path="nav.jpg",quality=90)
    assert nav.evaluate('e=>document.activeElement===e')
    assert not any(x['kind'].startswith('clipped') for x in before)
    assert any(i['kind']=='focus-outside-scrollport' for i in p.evaluate(scan))
    p.add_style_tag(content="@media(max-width:480px){.top{flex-wrap:wrap}.top-copy{min-width:min-content}}")
    p.evaluate("""()=>{const n=document.querySelector('nav.rooms')
    function reveal(e){const a=e.getBoundingClientRect(),b=n.getBoundingClientRect()
     if(a.right>b.right)n.scrollLeft+=Math.ceil(a.right-b.right)
     else if(a.left<b.left)n.scrollLeft-=Math.ceil(b.left-a.left)}
    reveal(document.activeElement)
    n.addEventListener('focusin',e=>{if(e.target.matches(':focus-visible'))requestAnimationFrame(()=>reveal(e.target))})}""")
    p.keyboard.press('Shift+Tab');p.wait_for_timeout(180)
    p.keyboard.press('Tab');p.wait_for_timeout(280)
    assert nav.evaluate("e=>e===document.activeElement&&e.getBoundingClientRect().right<=innerWidth")
    assert not any(z['kind']=='focus-outside-scrollport' for z in p.evaluate(scan))
    p.screenshot(path='nav-repair.jpg',quality=90)
    p.keyboard.press('Enter');p.wait_for_timeout(300)
    assert 'Opening Night' in p.locator('h1').inner_text()
    print('Scrollable room nav reached and selected')
    continue
   def detects(probe):
    x,y=center(button(p))
    return any(abs(i['box'][0]+i['box'][2]/2-x)<=1 and abs(i['box'][1]+i['box'][3]/2-y)<=1 for i in p.evaluate(probe))
   assert not detects(old) and detects(scan)
   p.add_style_tag(content=css);p.wait_for_timeout(300)
   print('after',p.evaluate(scan))
   assert not detects(scan)
   assert not errors
print('PASS')


