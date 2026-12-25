from jobs import *
sys.path.insert(0,str(folder(504)))
from natural import browser
from common import application
from compat import install
install()
import re,time
dest=here/'chat';dest.mkdir(exist_ok=True)
geometry=(folder(504)/'visible.js').read_text()
one='Cue 8469';two='Cue 7591';draft='Front entrance\nPlease check the signs\nBring two stands\nBefore noon'
def field(p):
 t=p.locator('textarea:visible,[contenteditable=true]:visible,input[placeholder*="message" i]:visible')
 if t.count()!=1:t=p.locator('textarea:visible').last
 return t
def button(p):
 s=p.locator('button[aria-label*="send" i]:visible,button[title*="send" i]:visible,button[id*="send" i]:visible,button.send:visible,button[type=submit]:visible')
 if s.count()!=1:s=p.get_by_role('button',name=re.compile('^send',re.I))
 return s.last
def value(p):return field(p).evaluate("e=>'value' in e?e.value:e.innerText")
def typein(p,s,individual=False):
 t=field(p);t.click();p.keyboard.press('Control+a')
 if individual:p.keyboard.type(s,delay=55)
 else:p.keyboard.insert_text(s)
 p.wait_for_timeout(600)
def textcounts(p):
 text=p.locator('body').inner_text()
 return [text.count(v) for v in (one,two)]
def snapshot(p):return [value(p),*textcounts(p)]
def center(btn):
 box=btn.bounding_box();assert box
 return box['x']+box['width']/2,box['y']+box['height']/2
def run(b,n,file,kind):
 path=dest/f'{n}-{file.stem}-{kind}.json'
 if path.exists():return
 result={'key':file.stem,'study':n,'kind':kind,'source':sha(file.read_bytes())}
 try:
  with application(b,file,390 if kind=='resize' else 1280) as (tab,errors):
   result['errors']=errors
   def page():
    p=tab();p.bring_to_front();p.wait_for_timeout(700);p.set_default_timeout(2200);return p
   p=page()
   if kind=='resize':
    p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(400)
    typein(p,draft)
    for index,(w,h) in enumerate([(390,844),(390,430),(680,360),(390,844)]):
     p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(600)
     t=field(p);btn=button(p);g=p.evaluate(geometry)
     measure=t.evaluate("e=>[e===document.activeElement,e.selectionEnd===e.value?.length,e.scrollHeight-e.clientHeight-e.scrollTop]")
     visible=btn.evaluate("e=>{let r=e.getBoundingClientRect();return [.1,.5,.9].every(x=>[.15,.5,.85].every(y=>e.contains(document.elementFromPoint(r.left+x*r.width,r.top+y*r.height))))}")
     result[str(index)]=dict(same=value(p)==draft,focus=measure[0],caretEnd=measure[1],bottomGap=measure[2],reachable=visible and btn.is_enabled(),overflow=g['overflow'],intersections=g['total'],image=sha(p.screenshot(path=path.with_suffix('.'+str(index)+'.jpg'),quality=85)))
     if index==2:wide=center(btn)
    p.set_viewport_size(dict(width=680,height=360));p.wait_for_timeout(580)
    p.mouse.click(*center(button(p)));p.wait_for_timeout(650)
    result['sent']=[value(p)=='',p.locator('body').inner_text().count('Bring two stands')]
   elif kind in ('insert','typing','keyboard','outside'):
    typein(p,one,kind=='typing');btn=button(p)
    if kind=='keyboard':btn.focus();p.keyboard.press('Enter')
    elif kind=='outside':
     p.mouse.move(*center(btn));p.mouse.down();p.mouse.move(2,2,steps=12);p.mouse.up()
    else:btn.click()
    p.wait_for_timeout(570);result['sent']=snapshot(p)
    if kind in ('insert','typing'):
     typein(p,two,kind=='typing')
     result['history']=[value(p)]
     for k in ['Control+z','Control+z','Control+Shift+z','Control+Shift+z']:
      p.keyboard.press(k);p.wait_for_timeout(250);result['history'].append(value(p))
   elif kind=='room':
    typein(p,one)
    for target in (['Loans','Installation'] if n==509 else ['Food Court','Seed Exchange']):
     choice=p.get_by_text(re.compile('^#?\\s*'+target+'$',re.I)).first
     if not choice.is_visible():choice=p.locator('button:visible,[role=button]:visible').filter(has_text=re.compile(target,re.I)).first
     if n==516 and file.stem=='show2-astra-control':choice=p.locator('button.navitem:visible').filter(has_text=target).first
     choice.click();p.wait_for_timeout(500)
     result[target]=value(p)
   else:
    typein(p,one);q=page();result['shared']=value(q)
    p.bring_to_front();p.wait_for_timeout(500);btn=button(p)
    p.mouse.move(*center(btn));p.mouse.down();p.wait_for_timeout(160)
    q.bring_to_front();q.wait_for_timeout(450);result['hidden']=p.evaluate('document.hidden')
    if kind!='same':typein(q,two)
    result['intermediate']=value(p)
    if kind=='retype':typein(q,one)
    p.bring_to_front();p.wait_for_timeout(530)
    result['before']=value(p)
    p.mouse.up();p.wait_for_timeout(620);result['after']=snapshot(p)
    q.close();p.close();p=page();result['reopen']=snapshot(p)
    if kind!='same' and value(p) and button(p).is_enabled():
     button(p).click();p.wait_for_timeout(560);result['fresh']=snapshot(p)
 except Exception as e:result['issue']=type(e).__name__+' '+str(e)[:150]
 path.write_text(json.dumps(result));print(path.name,result.get('issue','ok'),flush=True)
if __name__=='__main__':
 with browser() as b:
  for n,runname,m,arm,file,r in jobs():
   if n==515 or not r['valid'] or (n==516 and file.stem=='show2-astra-control'):continue
   for kind in ['resize','keyboard','outside','room','insert','typing','same','replace','retype']:run(b,n,file,kind)
