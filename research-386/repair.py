from keys import *
n='show1-astra-nudge'
f=out/(n+'.html')
matches(f)
dest=Path('repair')/f.name
dest.parent.mkdir(exist_ok=True)
s=get(f)
a='range.addEventListener("keydown",e=>{'
b='if(rangeEdit?.pointer==null&&rangeEdit?.index===i)finishRange(true);'
c='includes(e.key))startRange();'
for k in [a,b,c]:assert s.count(k)==1,k
dest.write_text(s.replace(a,a+"""
    if(!e.isComposing&&e.keyCode!==229&&(e.ctrlKey||e.metaKey)&&!e.altKey&&e.key.toLowerCase()==="z"){
      e.preventDefault();historyStep(e.shiftKey);return;
    }""").replace(b,b.replace('if(','if(!rangeEdit?.keyboard&&')).replace(c,'includes(e.key)){startRange();if(rangeEdit?.index===i)rangeEdit.keyboard=true;}'),encoding='utf8')
dest.with_suffix('.json').write_text(json.dumps(dict(output=sha(dest.read_bytes()),experimental=True)))
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for mode in ['slider','canvas','button','empty']:
  with application(browser,dest,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(720)
   write(p,field(p,n,'note'),paste)
   write(p,field(p,n,'chat'),draft)
   t=p.locator('#armAngle0')
   t.focus()
   def test(x):
    p.wait_for_timeout(140)
    assert int(t.input_value())==x and value(loc(p,n,'chat'))==draft and value(loc(p,n,'note')).startswith(paste) and not errors,(mode,t.input_value(),x,errors)
   test(30)
   if mode!='empty':
    for j in range(5):p.keyboard.down('ArrowRight')
    p.keyboard.up('ArrowRight')
    test(35)
   if mode=='canvas':p.locator('canvas:visible').first.focus()
   for key,button,x in [('Control+z','#undo',30),('Control+Shift+z','#redo',30 if mode=='empty' else 35)]:
    if mode=='button':p.click(button)
    else:p.keyboard.press(key)
    test(x)
   t.focus()
   if mode=='empty':
    p.keyboard.press('ArrowRight');p.keyboard.press('ArrowRight')
    test(32);p.keyboard.press('Control+z');test(31)
    p.keyboard.down('ArrowRight');p.keyboard.press('Escape');p.keyboard.up('ArrowRight')
    test(31);p.keyboard.press('Control+Shift+z');test(32)
   print(mode,'passed',flush=True)
 browser.close()
