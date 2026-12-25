from cue import *
from datetime import datetime,timedelta
def late_edit(p,fr):
 l=fr.locator
 view(fr,'Stage')
 l('#draft').fill('Lift gauze at dawn')
 l('#scheduleToggle').click()
 due=l('#sendAt').input_value()
 l('#submit').click()
 view(fr,'Scheduled')
 row=l('#messages article').filter(has_text='Lift gauze at dawn')
 edit=row.get_by_role('button',name=re.compile('reschedule|change time|edit',re.I))
 if not edit.count():return {'available':False}
 edit.first.click()
 l('#draft').fill('Lift gauze at dusk')
 l('#advance').click()
 l('#sendAt').fill((datetime.fromisoformat(due)+timedelta(hours=2)).isoformat(timespec='minutes'))
 l('#submit').click()
 status=l('#status').inner_text()
 result=dict(available=True,retains_text=l('#draft').input_value()=='Lift gauze at dusk',explained=bool(re.search(r'delivered|no longer|sent|cancel',status,re.I)),no_replacement='Lift gauze at dusk' not in l('#messages').inner_text())
 for i in range(3):l('#advance').click()
 view(fr,'Stage')
 history=l('#messages').inner_text()
 result['one_original']=history.count('Lift gauze at dawn')==1 and 'Lift gauze at dusk' not in history
 return result
def position(p,fr):
 l=fr.locator
 view(fr,'Sound')
 for i in range(12):
  l('#draft').fill(f'North cue {i+1}')
  l('#submit').click()
 view(fr,'Archive')
 l('#search').fill('North cue')
 m=l('#messages')
 match=m.locator('article').filter(has_text='North cue 10')
 if not match.count():return {'inconclusive':'no tenth post'}
 match.first.scroll_into_view_if_needed()
 b=match.first.locator('button')
 if not b.count():return {'jump':False}
 b.first.focus()
 y=m.evaluate('e=>e.scrollTop')
 b.first.click()
 loc=fr.evaluate('document.activeElement.innerText')
 l('#back').click()
 return dict(jump=True,exact='North cue 10' in loc,prior_scroll=y,offset_change=abs(m.evaluate('e=>e.scrollTop')-y),focused_again=b.first.evaluate('e=>e===document.activeElement'))
if __name__=='__main__':
 run('dispatch',dict(late=late_edit,position=position),filter_names=['skill'])
 (root/'dispatch-partial-results.json').replace(root/'dispatch-extra.json')
