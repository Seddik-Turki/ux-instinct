from probe import *
def room(p,n):
 b=p.locator(f'button[data-view="{n}"]:visible').first
 if not b.count():b=p.get_by_role('button',name=re.compile(n,re.I)).first
 b.click()
 p.wait_for_timeout(190)
 assert n.lower() in p.locator('h1').first.inner_text().lower()
def field(p):return p.locator('textarea').first
def send(p,t):
 field(p).fill(t)
 p.locator('button#send, form button[type=submit]').first.click()
 p.wait_for_timeout(450)
def feed(p,t):
 return p.locator('main').first.inner_text().count(t)
def keys(tab,r,w):
 p=tab()
 room(p,'Lighting')
 for i,key in enumerate(['Enter','Control+Enter','Meta+Enter','Shift+Enter','composition']):
  msg=f'Wash {i+578}'
  e=field(p)
  e.fill(msg)
  if key=='composition':e.evaluate("""e=>e.dispatchEvent(new KeyboardEvent('keydown',{bubbles:true,cancelable:true,key:'Enter',code:'Enter',isComposing:true,ctrlKey:true,keyCode:229}))""")
  else:e.press(key)
  p.wait_for_timeout(430)
  t=e.input_value()
  r[key]={'copies':feed(p,msg),'break':'\n' in t,'retained':msg in t}
 r['success']=r['Enter']==dict(copies=0,retained=True,**{'break':True}) and all(r[k]['copies']==1 and not r[k]['retained'] for k in ('Control+Enter','Meta+Enter'))
def online(p,on):
 def state():
  s=p.locator('#connection').inner_text().lower()
  assert 'offline' in s or 'connected' in s or 'online' in s,s
  return 'offline' not in s
 if state()!=on:p.locator('#toggle').click()
 p.wait_for_timeout(520)
 assert state()==on
def delivery(tab,r,w):
 a=tab()
 room(a,'Lighting')
 online(a,False)
 b=tab()
 room(b,'Sound')
 send(a,'Cue 963')
 field(b).fill('Hold 736')
 b.wait_for_timeout(800)
 c=tab()
 room(c,'Outbox')
 r['queued']=feed(c,'Cue 963')
 online(c,True)
 c.wait_for_timeout(1100)
 room(c,'Lighting')
 r['copies']=feed(c,'Cue 963')
 room(c,'Sound')
 r['wrong']=feed(c,'Cue 963')
 r['fresh']=field(c).input_value()=='Hold 736'
 r['original']=field(b).input_value()=='Hold 736'
 r['success']=r['queued']==1 and r['copies']==1 and not r['wrong'] and r['original']
def reply(tab,r,w):
 p=tab()
 room(p,'Wardrobe')
 send(p,'Cuff 141')
 msg=p.locator('article').filter(has_text='Cuff 141').last
 msg.get_by_role('button',name=re.compile('reply',re.I)).first.click()
 field(p).fill('Mend 817')
 room(p,'Sound')
 r['leak']='Mend 817' in field(p).input_value()
 room(p,'Wardrobe')
 r['text']=field(p).input_value()=='Mend 817'
 send(p,'Mend 817')
 sent=p.locator('article').filter(has_text='Mend 817').last
 r['target']='Cuff 141' in sent.inner_text()
 r['success']=r['text'] and r['target'] and not r['leak']
if __name__=='__main__':run('wing',[keys,delivery,reply])
