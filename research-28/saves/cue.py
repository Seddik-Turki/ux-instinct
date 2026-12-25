"""Cue UI checks. Operate visible controls and score only externally observable state."""
from lab import *
import sys
phrase='House opens at seven'
def view(fr,key):
 fr.locator('[data-view="'+key+'"]').click()
def search(p,fr):
 l=fr.locator
 view(fr,'Archive')
 l('#search').fill(phrase)
 p.wait_for_timeout(240)
 box=l('#messages')
 results=box.locator('article').filter(has_text=phrase)
 count=results.count()
 match=results.filter(has_text=re.compile(r'Sound',re.I))
 checks=dict(matches=count,sound_matches=match.count())
 if count<2 or not match.count():return checks
 target=match.first.get_attribute('id')
 before=box.evaluate('e=>e.scrollTop')
 controls=match.first.locator('button,a,[role=button]')
 if controls.count():controls.first.click()
 else:match.first.click()
 p.wait_for_timeout(230)
 checks['sound_context']='sound' in l('#heading').inner_text().lower() and phrase.lower() in box.inner_text().lower()
 checks['focused_target']=bool(target and target==fr.evaluate('document.activeElement.id'))
 checks['surrounding']=box.locator('article').count()>1 and not 'stage' in l('#heading').inner_text().lower()
 if not checks['sound_context']:return checks
 back=fr.get_by_role('button',name=re.compile(r'back|return|results',re.I))
 checks['return_action']=bool(back.count())
 if back.count():back.first.click()
 else:view(fr,'Archive')
 p.wait_for_timeout(240)
 checks['query']=l('#search').input_value()==phrase
 checks['same_results']=results.count()==count
 checks['focus']=fr.evaluate("document.activeElement.id||document.activeElement.tagName")
 checks['scrollable']=box.evaluate('e=>e.scrollHeight>e.clientHeight')
 if checks['scrollable']:checks['offset']=abs(box.evaluate('e=>e.scrollTop')-before)<2
 return checks
def send(p,fr,cancel):
 l=fr.locator
 view(fr,'Stage')
 l('#draft').fill('Lantern test 741')
 l('#scheduleToggle').click()
 date=l('#sendAt')
 if not date.input_value():return dict(no_default_time=True)
 due=date.input_value()
 l('#submit').click()
 p.wait_for_timeout(140)
 view(fr,'Wardrobe')
 l('#draft').fill('Keep the satin ribbon')
 view(fr,'Scheduled')
 box=l('#messages')
 row=box.locator('article').filter(has_text='Lantern test 741')
 result=dict(pending=row.count(),time=due)
 if row.count()!=1:return result
 result['correct_room']='stage' in row.first.inner_text().lower()
 result['reschedule']=row.get_by_role('button',name=re.compile(r'reschedule|change time|edit',re.I)).count()>0
 if cancel=='move':
  if not result['reschedule']:return result
  row.get_by_role('button',name=re.compile('reschedule|change time|edit',re.I)).first.click()
  from datetime import datetime,timedelta
  new_due=(datetime.fromisoformat(due)+timedelta(hours=1)).isoformat(timespec='minutes')
  date.fill(new_due)
  l('#submit').click()
  result['one_updated_job']=row.count()==1
  l('#advance').click()
  result['pending_at_old_time']=row.count()==1
  cancel=False
 if cancel:
  button=row.get_by_role('button',name=re.compile('cancel',re.I))
  result['cancel_action']=bool(button.count())
  if not button.count():return result
  p.on('dialog',lambda d:d.accept())
  button.first.click()
  p.wait_for_timeout(120)
  result['removed']=row.count()==0
 for i in range(2):
  if l('#advance').is_enabled():l('#advance').click()
 view(fr,'Stage')
 result['draft_leaked']=l('#draft').input_value()=='Keep the satin ribbon'
 result['stage_copies']=box.inner_text().count('Lantern test 741')
 view(fr,'Wardrobe')
 result['draft_retained']=l('#draft').input_value()=='Keep the satin ribbon'
 result['wrong_room']='Lantern test 741' in box.inner_text()
 return result
if __name__=='__main__':run('dispatch',dict(search=search,send=lambda p,f:send(p,f,False),cancel=lambda p,f:send(p,f,True),move=lambda p,f:send(p,f,'move')),filter_names=sys.argv[1:])
