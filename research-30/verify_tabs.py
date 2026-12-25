from validate import *
def check(b,w,url):
 p=b.new_page(offline=True,viewport={'width':w,'height':900})
 p.set_default_timeout(3800)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:100]))
 p.goto(url)
 results={}
 for label in 'AB':
  p.click('#solo'+label)
  shell=p.frame_locator('iframe[title="Version '+label+'"]')
  def tab(n):
   shell.get_by_role('button',name='Tab '+str(n)).click()
   return shell.frame_locator('iframe[title="Session '+str(n)+'"]')
  def room(f,name):
   f.locator('[data-view="'+name+'"]').click()
   p.wait_for_timeout(330)
  def network(f,state):
   c=f.locator('#network')
   if c.get_attribute('aria-checked')!=str(state).lower():c.click()
   p.wait_for_timeout(550)
  a=tab(1)
  room(a,'Timing')
  network(a,False)
  c=tab(2)
  room(c,'Launch')
  a=tab(1)
  a.locator('textarea').fill('Red kite')
  a.locator('#send').click()
  p.wait_for_timeout(900)
  c=tab(2)
  c.locator('textarea').fill('Ready')
  p.wait_for_timeout(900)
  shell.get_by_role('button',name='Reopen active tab').click()
  p.wait_for_timeout(430)
  room(c,'Outbox')
  n=c.locator('#feed').inner_text().count('Red kite')
  network(c,True)
  p.wait_for_timeout(1000)
  room(c,'Timing')
  count=c.locator('#feed').inner_text().count('Red kite')
  room(c,'Launch')
  results[label]=[n,count,c.locator('textarea').input_value()=='Ready']
 p.click('#show')
 new=p.locator('#result').inner_text().split(' on ')[1][0]
 score={'2.11':results[new],'2.10.6':results['B' if new=='A' else 'A'],'errors':errors}
 print(w,score,flush=True)
 p.close()
 assert not errors and score['2.11']==[1,1,True] and score['2.10.6']==[0,0,True]
 return score
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  url=(root/'Two-tabs.html').as_uri()
  scores={w:[test(b,w,url),check(b,w,url)] for w in [390,1280]}
  (root/'tabs-checked.json').write_text(json.dumps(scores,indent=2))
  b.close()
