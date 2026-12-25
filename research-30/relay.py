import re
from real import *
def probe(tab,r):
 p=tab()
 l=p.locator
 field=l('textarea').first
 def room(name):
  l('[data-view="'+name+'"]').click()
  p.wait_for_timeout(110)
 def network(online):
  switch=l('#network')
  if (switch.get_attribute('aria-checked')=='true')!=online:switch.click()
  p.wait_for_timeout(120)
  assert switch.get_attribute('aria-checked')==str(online).lower()
 def send(text):
  field.fill(text)
  l('#send').click()
  p.wait_for_timeout(180)
 msg='Kite 928'
 keep='Draft 624'
 room('Timing')
 network(False)
 send(msg)
 room('Launch')
 field.fill(keep)
 room('Outbox')
 r['queue']=l('#feed').inner_text().count(msg)
 room('Launch')
 network(True)
 network(False)
 network(True)
 p.wait_for_timeout(1150)
 r['draft_after_reconnect']=field.input_value()==keep
 r['wrong_room']=msg in l('#feed').inner_text()
 room('Timing')
 r['copies']=l('#feed').inner_text().count(msg)
 r['sender_cleared']=field.input_value()==''
 room('Outbox')
 rows=l('#feed article').filter(has_text=msg)
 r['outbox_mentions_after']=l('#feed').inner_text().count(msg)
 r['done_after']=rows.locator('.micro').filter(has_text=re.compile(r'\bdone\b',re.I)).count()
 r['pending_after']=r['outbox_mentions_after']-r['done_after']
 room('Timing')
 field.fill('One')
 field.press('Shift+Enter')
 field.press_sequentially('Two')
 r['multiline']=field.input_value()=='One\nTwo'
 field.press('Enter')
 p.wait_for_timeout(260)
 def delivered():return not field.input_value() and 'One' in l('#feed').inner_text() and 'Two' in l('#feed').inner_text()
 r['enter_by_260ms']=delivered()
 p.wait_for_timeout(950)
 r['enter_sent']=delivered()
 network(False)
 for i in range(2):send('Double 747')
 room('Outbox')
 r['queued_identical']=l('#feed').inner_text().count('Double 747')
 p.wait_for_timeout(400)
 p.reload()
 p.wait_for_timeout(350)
 room('Outbox')
 r['pending_on_reload']=l('#feed').inner_text().count('Double 747')
 network(True)
 p.wait_for_timeout(1300)
 room('Timing')
 r['identical_delivered']=l('#feed').inner_text().count('Double 747')
 room('Launch')
 r['draft_on_reload']=field.input_value()==keep
if __name__=='__main__':run_suite('relay',probe)

