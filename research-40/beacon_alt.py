from probe import *
def room(p,n):
 btn=p.locator('[data-view="'+n+'"]').first
 if not btn.count():btn=p.get_by_role('button',name=re.compile(n,re.I)).first
 btn.click()
 p.wait_for_timeout(170)
 assert n.lower() in ' '.join(p.locator('#title,h1').all_inner_texts()).lower(),n
def field(p):return p.locator('textarea').first
def online(p,want):
 btn=p.locator('[role=switch]').first
 if btn.get_attribute('aria-checked')!=str(want).lower():btn.click()
 p.wait_for_timeout(330)
 assert btn.get_attribute('aria-checked')==str(want).lower()
def feed(p):return p.locator('#feed').first
def send(p,msg):
 field(p).fill(msg)
 p.locator('button.send').click()
 p.wait_for_timeout(470)
def delivery(tab,r,w):
 a=tab()
 room(a,'Newsroom')
 online(a,False)
 b=tab()
 room(b,'Studio')
 room(a,'Newsroom')
 send(a,'Early cue 672')
 r['local']=feed(a).inner_text().count('Early cue 672')
 field(b).fill('Second note 420')
 b.wait_for_timeout(810)
 c=tab()
 room(c,'Outbox')
 r['queued']=feed(c).inner_text().count('Early cue 672')
 online(c,True)
 c.wait_for_timeout(1300)
 room(c,'Studio')
 r['draft']=field(c).input_value()=='Second note 420'
 r['misrouted']='Early cue 672' in feed(c).inner_text()
 room(c,'Newsroom')
 r['received']=feed(c).inner_text().count('Early cue 672')
 r['sender_clear']=not field(c).input_value()
 room(c,'Outbox')
 r['outbox_mentions']=feed(c).inner_text().count('Early cue 672')
 r['original_draft']=field(b).input_value()=='Second note 420'
 b.reload()
 room(b,'Studio')
 r['same_tab_reload']=field(b).input_value()=='Second note 420'
 r['success']=r['queued']==r['received']==1 and r['draft'] and not r['misrouted']
def reply(tab,r,w):
 a=tab()
 room(a,'Traffic')
 send(a,'Driver 392')
 a.wait_for_timeout(750)
 feed(a).locator('button.reply').last.click()
 quote=a.locator('form .context')
 r['bound']=quote.is_visible() and 'Driver 392' in quote.inner_text()
 field(a).fill('Confirm 568')
 room(a,'Studio')
 r['leaked']=quote.is_visible() or 'Confirm 568' in field(a).input_value()
 room(a,'Traffic')
 r['text']=field(a).input_value()=='Confirm 568'
 r['target']=quote.is_visible() and 'Driver 392' in quote.inner_text()
 r['success']=r['bound'] and not r['leaked'] and r['target'] and r['text']
if __name__=='__main__':run('beacon',[delivery,reply])
