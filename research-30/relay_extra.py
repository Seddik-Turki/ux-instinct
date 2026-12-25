from extra import *
def room(p,name):
 p.locator('[data-view="'+name+'"]').click()
 p.wait_for_timeout(120)
def field(p):return p.locator('textarea').first
def send(p,text):
 field(p).fill(text)
 p.click('#send')
 p.wait_for_timeout(180)
def set_online(p,target):
 button=p.locator('#network')
 if button.get_attribute('aria-checked')!=str(target).lower():button.click()
 p.wait_for_timeout(200)
def run(tab,r):
 a=tab()
 room(a,'Timing')
 set_online(a,False)
 other=tab()
 room(other,'Launch')
 room(a,'Timing')
 send(a,'Tiller 218')
 field(other).fill('Spare 874')
 other.wait_for_timeout(560)
 c=tab()
 room(c,'Outbox')
 r['queued_after_other_tab']=c.inner_text('#feed').count('Tiller 218')
 set_online(c,True)
 c.wait_for_timeout(1300)
 room(c,'Timing')
 r['copies_after_other_tab']=c.inner_text('#feed').count('Tiller 218')
 room(c,'Launch')
 r['wrong_room_after_tab']=c.inner_text('#feed').count('Tiller 218')
 r['other_draft']=field(c).input_value()=='Spare 874'
 a.close()
 other.close()
 room(c,'Marina')
 send(c,'Sky 155')
 c.wait_for_timeout(830)
 row=c.locator('#feed article').filter(has_text='Sky 155').first
 row.get_by_role('button',name=re.compile('reply',re.I)).first.click()
 field(c).fill('Line 731')
 room(c,'Launch')
 r['reply_leaked']=c.locator('#composer').inner_text().count('Sky 155')>0
 room(c,'Marina')
 r['reply_intact']='Sky 155' in c.locator('#composer').inner_text()
 r['reply_text']=field(c).input_value()=='Line 731'
 if r['reply_text']:
  c.click('#send')
  c.wait_for_timeout(1000)
  response=c.locator('#feed article').filter(has_text='Line 731').last
  r['quote_matches']='Sky 155' in response.inner_text()
  if r['quote_matches']:
   link=response.locator('.quote,button,a').filter(has_text='Sky 155').first
   if link.count():
    r['quote_keyboard']=link.evaluate('e=>e.tabIndex>=0')
    link.click()
    c.wait_for_timeout(300)
    r['target_focus']=row.evaluate("e=>e===document.activeElement||e.contains(document.activeElement)")
 for j in range(6):send(c,'Follow-up '+str(j))
 c.wait_for_timeout(900)
 feed=c.locator('#feed')
 feed.evaluate('e=>e.scrollTop=40')
 c.wait_for_timeout(250)
 pre=feed.evaluate('e=>[e.scrollHeight-e.clientHeight,e.scrollTop]')
 if pre[0]>140:
  set_online(c,False)
  c.wait_for_timeout(330)
  r['scroll_change']=feed.evaluate('e=>e.scrollTop')-pre[1]
if __name__=='__main__':run_suite('relay',run)


