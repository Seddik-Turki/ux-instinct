from probe import *
def room(p,n):
 b=p.locator('#channels button:visible').filter(has_text=re.compile(n,re.I)).first
 if not b.count():b=p.get_by_role('button',name=re.compile(n,re.I)).first
 b.click()
 p.wait_for_timeout(200)
 assert n in p.locator('#chatTitle,#title,.chat-head h1').inner_text()
def field(p):return p.locator('textarea:visible').first
def feed(p,msg):return p.locator(':is(#messages,#list,[role=log])').inner_text().count(msg)
def reply(tab,r,w):
 p=tab()
 room(p,'Platform')
 row=p.locator(':is(#messages,#list,[role=log]) article').first
 quote=row.locator('.body').inner_text()[:23]
 row.hover()
 row.get_by_role('button',name=re.compile('reply',re.I)).first.click()
 marker='Pin 272'
 field(p).fill(marker)
 room(p,'Workshop')
 r['isolated']=marker not in field(p).input_value() and not p.locator('#replyPreview,#preview,.reply-preview,.preview').is_visible()
 room(p,'Platform')
 r['draft']=field(p).input_value()==marker
 r['quote']=p.locator('#replyPreview,#preview,.reply-preview,.preview').is_visible() and quote in p.locator('#replyPreview,#preview,.reply-preview,.preview').inner_text()
 if r['draft']:
  p.locator('#send').click()
  p.wait_for_timeout(450)
  rows=p.locator(':is(#messages,#list,[role=log]) article').filter(has_text=marker)
  r['sent']=rows.count()==1 and quote in rows.first.inner_text()
 r['success']=all(r.get(x,False) for x in ('isolated','draft','quote','sent'))
def connected(p):
 label=p.locator('#connection,button.connection').inner_text().lower()
 assert re.search('offline|connected|online',label),label
 return 'offline' not in label
def delivery(tab,r,w):
 p=tab()
 room(p,'Platform')
 if connected(p):p.locator('#connection,button.connection').click()
 p.wait_for_timeout(700)
 assert not connected(p),'offline toggle incomplete'
 msg='Track 846'
 draft='Spare 319'
 field(p).fill(msg)
 p.locator('#send').click()
 p.wait_for_timeout(500)
 r['queued']=feed(p,msg)==1 and bool(re.search('queued|pending|waiting',p.locator(':is(#messages,#list,[role=log])').inner_text(),re.I))
 room(p,'Workshop')
 field(p).fill(draft)
 p.wait_for_timeout(1100)
 p.close()
 p=tab()
 r['still_offline']=not connected(p)
 room(p,'Platform')
 r['after_close']=feed(p,msg)==1
 if not connected(p):p.locator('#connection,button.connection').click()
 p.wait_for_timeout(1200)
 r['one']=feed(p,msg)==1 and connected(p)
 row=p.locator(':is(#messages,#list,[role=log]) article').filter(has_text=msg)
 r['sent']=row.count()==1 and not re.search('queued|pending|waiting|failed',row.first.inner_text(),re.I)
 room(p,'Workshop')
 r['other_draft']=field(p).input_value()==draft and not feed(p,msg)
 room(p,'Platform')
 r['final']=feed(p,msg)==1
 r['success']=all(r.get(k) for k in ('queued','after_close','one','sent','other_draft','final'))
def keys(tab,r,w):
 p=tab()
 room(p,'Platform')
 for i,k in enumerate(['Enter','Control+Enter','Meta+Enter','Shift+Enter','composition']):
  marker='Key '+str(i+417)
  e=field(p)
  e.fill(marker)
  if k=='composition':e.evaluate("""e=>e.dispatchEvent(new KeyboardEvent('keydown',{bubbles:true,cancelable:true,key:'Enter',code:'Enter',isComposing:true,keyCode:229}))""")
  else:e.press(k)
  p.wait_for_timeout(390)
  copies=feed(p,marker)
  text=e.input_value()
  r[k]='send' if copies==1 and not text else 'break' if not copies and marker in text and '\n' in text else 'held' if not copies and marker in text else 'unexpected'
 r['success']=r['composition']=='held' and r['Shift+Enter']=='break' and all(r[k]=='send' for k in ['Enter','Control+Enter','Meta+Enter'])
if __name__=='__main__':run('relay',[reply,delivery,keys])


