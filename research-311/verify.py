from repair import *
d=read(folder/(name+'.chat.json'))
outcomes=[]
def test(z,p,patch,mode,width):
 act(z,name,'home')
 step=dict(target='Hazel 527 ')
 recover(z,name,'chat',step)
 assert step['selected']=='Hazel 527 '
 act(z,name,'send')
 p.wait_for_timeout(520)
 t=field(z,name,'chat')
 blank=value(t)
 assert t.evaluate('e=>document.hasFocus()&&document.activeElement===e')
 p.keyboard.insert_text('Cotton 891')
 p.wait_for_timeout(520)
 text=value(t)
 for k in ['Control+z','Control+Shift+z']:
  p.keyboard.press(k)
  p.wait_for_timeout(250)
  assert value(t)==(blank if k=='Control+z' else text)
 act(z,name,'send')
 p.wait_for_timeout(660)
 log=loc(z,name,'log').inner_text()
 r=dict(mode=mode,width=width,patched=patch,blank=blank,text=text,once=log.count('Hazel 527')==log.count('Cotton 891')==1,unexpected='Birch 416' in log)
 print(r,flush=True)
 assert r['once'] and r['unexpected']!=patch and (text=='Cotton 891')==patch
 outcomes.append(r)
def fresh(z,patch):
 act(z,name,'home')
 assert value(field(z,name,'chat'))==''
 if patch:
  step=dict(target='Birch 416 ')
  recover(z,name,'chat',step)
  assert step['selected']=='Birch 416 '
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [1280,390]:
  if '--native' in sys.argv:
   for patch in [False,True]:
    with application(b,lab/'repaired.html' if patch else f,width) as (tab,errors):
     p=tab()
     p.add_init_script("(()=>{if(window!==top)return;localStorage.clear();for(const [key,v] of "+json.dumps(d['pairs'])+")localStorage.setItem(key,v)})()")
     p.reload()
     p.wait_for_timeout(780)
     test(p,p,patch,'native',width)
     p.close()
     p=tab()
     p.wait_for_timeout(800)
     fresh(p,patch)
     assert not errors,errors
  else:
   p=b.new_page(viewport=dict(width=width,height=860))
   p.set_default_timeout(5500)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:120]))
   if '--prep' in sys.argv:
    p.route('**/*',lambda r:r.fulfill(body=get(lab/'Review.html'),content_type='text/html'))
    p.goto('http://127.0.0.1/')
   else:assert p.goto('http://127.0.0.1:48731/311/Review').ok
   side=p.evaluate('sides[index]')
   for j in [0,1]:
    label='AB'[j]
    p.click('#solo'+label)
    p.wait_for_timeout(820)
    z=p.locator('#panels iframe').nth(j).element_handle().content_frame()
    test(z,p,j==side,'gallery',width)
    p.click('[data-reopen='+label+']')
    p.wait_for_timeout(1150)
    fresh(z,j==side)
   assert not errors,errors
   p.close()
 b.close()
Path('native.json' if '--native' in sys.argv else 'preflight.json' if '--prep' in sys.argv else 'live.json').write_text(json.dumps(outcomes,indent=2))
