from extra import *
def run(tab,r):
 p=tab()
 l=p.locator
 p.on('dialog',lambda d:d.accept())
 def visible(sel):return l(sel).first.is_visible()
 def open_saved():
  if not visible('#records'):l('#savedNav').click()
  p.wait_for_timeout(200)
 def new():
  open_saved()
  l('#newApp').click()
 def save():
  l('#save').click()
  p.wait_for_timeout(390)
 def notes():return l('textarea').first
 shows=l('#productions button')
 labels=[]
 for i,text in enumerate(('Balcony 715','Lobby 286')):
  if i:new()
  b=shows.nth(i)
  b.click()
  labels.append(b.inner_text())
  l('#shifts button').nth(i).click()
  notes().fill(text)
  save()
  open_saved()
  r['count'+str(i+1)]=l('#records article').count()
  if r['count'+str(i+1)]!=i+1:
   r['partial_support']='no new saved record'
   return
 def reopen(i):
  p.reload()
  open_saved()
  rows=l('#records article')
  row=next((row for row in rows.all() if row.locator('h3').count() and row.locator('h3').inner_text().lower() in labels[i].lower()),None)
  if row is None:raise ValueError('cannot identify saved production')
  row.get_by_role('button').first.click()
  p.wait_for_timeout(160)
  r['production'+str(i+1)]=shows.nth(i).get_attribute('aria-pressed')=='true'
  r['shift'+str(i+1)]=l('#shifts button').nth(i).get_attribute('aria-pressed')=='true'
  return notes().input_value()
 r['second']=reopen(1)=='Lobby 286'
 r['first']=reopen(0)=='Balcony 715'
 p.evaluate("""()=>{window.writes=0;window.orig=Storage.prototype.setItem;Storage.prototype.setItem=function(){window.writes++;throw new DOMException('Test','QuotaExceededError')}}""")
 notes().fill('Balcony retry 415')
 save()
 r['fault_hit']=p.evaluate('window.writes')>0
 r['retained']=notes().input_value()=='Balcony retry 415'
 status=l('[role=status],[role=alert],#notice,#error').all_inner_texts()
 r['failure_message']=' '.join(status)[:140]
 r['truthful']=bool(re.search(r'couldn.t|unable|failed|could not|can.t|not saved|cannot|unavailable|storage (?:full|error)',r['failure_message'],re.I)) if r['fault_hit'] else None
 p.evaluate('()=>{Storage.prototype.setItem=window.orig}')
 save()
 r['retry']=reopen(0)=='Balcony retry 415'
 r['other']=reopen(1)=='Lobby 286'
 l('#form button[type=submit]').click()
 p.wait_for_timeout(250)
 r['rejected']=visible('#form') and not visible('#review')
 r['retained_after_submit']=notes().input_value()=='Lobby 286'
if __name__=='__main__':run_suite('roster',run)
