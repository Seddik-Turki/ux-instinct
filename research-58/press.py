from probe import *
marks=['Azure 218','Ochre 654']
def body(p):
 x=p.locator('textarea:visible').first
 if not x.count():raise ValueError('Identify the chapter field manually')
 return x
def values(p):return [m in body(p).input_value() for m in marks]
def switch(p,i):
 btn=p.locator('nav button:visible, #nav button:visible')
 if btn.count()!=3:raise ValueError('Identify chapter buttons')
 btn.nth(i).click()
 p.wait_for_timeout(280)
def edit(p,i):
 field=body(p)
 field.focus()
 field.press('Control+Home')
 p.keyboard.insert_text(marks[i]+' ')
 assert values(p)[i]
def durable(tab,r,w):
 p=tab()
 edit(p,0)
 switch(p,1)
 edit(p,1)
 p.wait_for_timeout(2000)
 p.close()
 p=tab()
 for i in (0,1):
  switch(p,i)
  r[str(i)]=values(p)
 r['both']=r['0']==[True,False] and r['1']==[False,True]
def separate(tab,r,w):
 a,b=tab(),tab()
 switch(b,1)
 if body(a).input_value()==body(b).input_value():raise ValueError('Both tabs show same chapter')
 edit(a,0)
 edit(b,1)
 a.wait_for_timeout(2100)
 r['live']=[values(a),values(b)]
 a.close()
 b.close()
 p=tab()
 for i in (0,1):
  switch(p,i)
  r[str(i)]=values(p)
 r['both']=r['0']==[True,False] and r['1']==[False,True]
def collision(tab,r,w):
 a,b=tab(),tab()
 assert body(a).input_value()==body(b).input_value()
 for p in (a,b):
  body(p).focus()
  body(p).press('Control+Home')
  body(p).press('Control+Shift+ArrowRight')
  p.evaluate("window.probeSelection=[document.activeElement.selectionStart,document.activeElement.selectionEnd]")
 for i,p in enumerate((a,b)):
  x=body(p)
  if p.evaluate('window.probeSelection')!=x.evaluate('e=>[e.selectionStart,e.selectionEnd]') or values(p)[1-i]:
   r['overlap']='second view refreshed before input'
   return
  p.keyboard.insert_text(marks[i]+' ')
 a.wait_for_timeout(2400)
 r['live']=[values(a),values(b)]
 a.close()
 b.close()
 p=tab()
 r['main']=values(p)
 r['controls']=p.locator('button:visible').all_inner_texts()[:12]
 btn=p.get_by_role('button',name=re.compile('history|versions',re.I)).first
 if not btn.count():return
 btn.click()
 p.wait_for_timeout(280)
 seen=[r['main']]
 for x in p.locator('summary:visible').all()[:12]:
  if not x.evaluate("e=>e.parentElement.open"):x.click()
  seen.append([m in x.locator('..').inner_text() for m in marks])
 seen.append([m in p.locator('body').inner_text() for m in marks])
 r['history']=seen
 r['visibleBoth']=all(any(xs[i] for xs in seen) for i in range(2))
if __name__=='__main__':run('press',[durable,separate,collision])
