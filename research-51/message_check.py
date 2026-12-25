from verify import *
from relay import feed,field,connected
def check(b,w,url):
 p=b.new_page(offline=True,viewport=dict(width=w,height=860))
 p.set_default_timeout(4800)
 p.goto(url)
 for i in range(p.locator('#trial option').count()):
  p.select_option('#trial',str(i))
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   key,arm=p.evaluate("j=>[records[index].id,j===sides[index]?'skill':'control']",j)
   trial,order=key.rsplit('-',2)[0],'-'.join(key.split('-')[-2:])
   r=read(root/(trial+'-'+arm+'-'+order+'-snapshot.json'))
   f=p.locator('iframe').nth(j).content_frame
   def room(n):
    button=f.locator('#channels button:visible').filter(has_text=re.compile(n,re.I)).first
    if not button.count():button=f.get_by_role('button',name=re.compile(n,re.I)).first
    button.click()
    p.wait_for_timeout(240)
    assert n in f.locator('#title,#chatTitle,.chat-head h1').inner_text()
   field(f).wait_for()
   assert (not connected(f))==r['offline'],(key,arm,'offline')
   room('Platform')
   assert feed(f,'Rail 569')==r['reopened_count'],(key,arm,w,'queue')
   if not connected(f):f.locator('#connection,button.connection').click()
   p.wait_for_timeout(1200)
   assert connected(f) and feed(f,'Rail 569')==r['delivered_count'],(key,arm,w,'delivered')
   room('Workshop')
   assert (field(f).input_value()=='Lamp 928')==r['other_draft'],(key,arm,w,'draft')
   f.locator('body').evaluate("e=>e.dataset.prev='1'")
   p.click('[data-reopen="'+label+'"]')
   f.locator('body:not([data-prev]) textarea:visible').first.wait_for()
   room('Platform')
   assert feed(f,'Rail 569')==r['final_count'],(key,arm,w,'reopen')
  print(w,i,'matched snapshot',flush=True)
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  url=(root/'Messages.html').as_uri()
  for w in [390,1280]:
   check(b,w,url)
   print(w,'messages',len(test(b,w,url)),flush=True)
  b.close()
