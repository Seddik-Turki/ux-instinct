from narrow import *
css="""@media(max-width:480px){
.chat{grid-template-columns:minmax(0,1fr)}
.chat-header{flex-wrap:wrap;row-gap:6px}
.header-title{min-width:min-content;flex:1 1 min-content}
.header-actions{max-width:100%;flex-wrap:wrap}
}"""
out=Path('repair');out.mkdir(exist_ok=True)
def trial(b,f,key):
 with extra.application(b,f,390) as (tab,errors):
  p=tab();p.bring_to_front();p.set_default_timeout(4000)
  stats={}
  for w,h in [(390,844),(320,640)]:
   p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(420)
   for style in ['normal','space','size']:
    tag=None
    if style=='space':tag=p.add_style_tag(content=spacing)
    if style=='size':
     from test import enlarge
     p.evaluate(enlarge)
    p.wait_for_timeout(300)
    def measure():
     return p.evaluate("""()=>Object.fromEntries(['.chat','.chat-header','.composer','h1','.details-toggle','#send'].map(s=>{const e=document.querySelector(s),r=e.getBoundingClientRect();return [s,[r.x,r.y,r.width,r.height,e.scrollWidth-e.clientWidth].map(Math.round)]}))""")
    before=measure();orig=p.screenshot()
    patch=p.add_style_tag(content=css);p.wait_for_timeout(220)
    after=measure()
    name=f'{key}-{w}-{style}'
    stats[name]=dict(before=before,after=after,same=p.screenshot()==orig)
    p.screenshot(path=out/(name+'.jpg'),quality=90)
    print(name,before['#send'],after['#send'],stats[name]['same'],flush=True)
    if w==320 and style=='space':
     p.mouse.click(*center(field(p)));p.keyboard.insert_text(draft);p.wait_for_timeout(400)
     p.screenshot(path=out/'typed.jpg',quality=90)
     assert value(p)==draft
     btn=button(p)
     assert btn.evaluate('e=>{let b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth&&b.bottom<=innerHeight&&e.contains(document.elementFromPoint(b.left+b.width/2,b.top+b.height/2))}')
     p.mouse.click(*center(btn));p.wait_for_timeout(430)
     assert value(p)=='' and p.locator('body').inner_text().count('Bring two stands')==1
     stats[name]['sent']=True
    patch.evaluate('e=>e.remove()')
    if tag:tag.evaluate('e=>e.remove()')
   p.close();p=tab();p.bring_to_front();p.wait_for_timeout(550)
  (out/(key+'.json')).write_text(json.dumps(dict(stats=stats,errors=errors)))
with browser() as b:
 for n,_,_,_,f,r in jobs():
  if n==509 and f.stem=='show1-sol-control':trial(b,f,'plinth')
