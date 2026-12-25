from trial import *
out=Path('last');out.mkdir(exist_ok=True)
def change(k):
 additions={
 'sol-1-control':'.thread{padding-inline:10px}.room-header-text{display:block}.room-header .icon{max-height:32px}.day,.message{margin-block:0;padding-block:0}.prep-notice{margin:0;padding-block:1px}.topbar{height:58px}.workspace{height:calc(100dvh - 58px)}.room-header{padding-block:0}.compose-box textarea{padding-block:1px;height:82px!important}.compose-note{margin:0}.room-header-text p{margin:0}.room-header h1{line-height:1}.message-content p{margin:0}',
 'sol-2-control':'.day,.message{margin-block:1px;padding-block:0}.room-header h1{margin:0}.room-header{display:grid;grid-template-columns:auto 1fr;gap:0 14px;align-items:center}.room-header p{grid-column:1/-1}',
 'astra-2-control':'.app{grid-template-rows:79px minmax(0,1fr)}.datebar{margin:2px}.composerbar{width:145px;flex-wrap:wrap;justify-content:end;padding:2px}.composer textarea{padding-inline:7px}.jumpbottom{position:static;align-self:end;flex:none;padding-block:2px}.composerfoot{padding-top:0}',
 'astra-1-control':'.date-divider{margin-block:3px}.roomhead{height:55px}', 'astra-1-skill':'.composer textarea{padding-block:0;height:86px!important;max-height:86px!important}.jump-row{padding-block:0;min-height:0}'
 }
 return patches(k)[:-1]+additions.get(k,'')+'}'
def run_test():
 with browser() as b:
  for k,p in each(b):
   if k not in ['sol-1-control']:continue
   row={}
   for w,h in [(1280,860),(390,844)]:
    p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(1700)
    a=p.screenshot()
    tag=p.add_style_tag(content=change(k));p.wait_for_timeout(400)
    row[str(w)]=a==p.screenshot()
    if w==1280:tag.evaluate('s=>s.remove()')
   if k=='astra-1-skill':
    field(p).evaluate("""e=>{let atEnd=false;function track(){atEnd=e.selectionStart===e.value.length&&e.scrollHeight-e.scrollTop-e.clientHeight<=2}e.addEventListener('input',()=>requestAnimationFrame(track));e.addEventListener('scroll',track);window.addEventListener('resize',()=>{if(atEnd&&document.activeElement===e&&e.selectionStart===e.value.length)requestAnimationFrame(()=>e.scrollTop=e.scrollHeight)})}""")
   rotate(p)
   row['text']=value(p)==draft
   row['focus']=field(p).evaluate('e=>document.activeElement===e')
   row['overflow']=p.evaluate('document.documentElement.scrollWidth-innerWidth')
   row['gap']=field(p).evaluate('e=>e.scrollHeight-e.clientHeight-e.scrollTop')
   p.screenshot(path=out/(k+'.jpg'),quality=92)
   p.mouse.click(*center(button(p)));p.wait_for_timeout(650)
   row['send']=[value(p)=='',p.locator('body').inner_text().count('Bring two stands')]
   (out/(k+'.json')).write_text(json.dumps(row))
   print(k,row,flush=True)
if __name__=='__main__':run_test()


