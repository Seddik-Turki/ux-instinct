"""Supplement to the planned separate keyboard and button checks. Test ordering and offsets."""
from folio import *
from extra import run_suite
def run(tab,r):
 p=tab()
 doc(p,0)
 last=paras(p).last
 old=last.inner_text()
 first=paras(p).first.inner_text()
 prefix='red clay, then '
 last.focus()
 last.press('Control+Home')
 p.keyboard.insert_text(prefix)
 p.wait_for_timeout(160)
 r['prepared']=last.inner_text()==prefix+old
 if not r['prepared']:return
 card=p.locator('#cards .card').filter(has_text=re.compile('terracotta',re.I)).first
 if not card.count():
  r['anchor_present']=False
  return
 r['anchor_present']=True
 card.get_by_role('button',name=re.compile('accept',re.I)).click()
 p.wait_for_timeout(200)
 expected=prefix+re.sub('red clay','terracotta',old,count=1,flags=re.I)
 r['second_not_first']=last.inner_text()==expected and paras(p).first.inner_text()==first
 suffix=' Extra 141'
 insert(p,last,suffix)
 p.wait_for_timeout(180)
 r['unrelated_typing']=last.inner_text()==expected+suffix
 p.keyboard.press('Control+z')
 p.wait_for_timeout(200)
 r['undo_typing_first']=last.inner_text()==expected and 'terracotta' not in p.inner_text('#cards').lower()
 p.keyboard.press('Control+z')
 p.wait_for_timeout(200)
 r['undo_review_second']=last.inner_text()==prefix+old and 'terracotta' in p.inner_text('#cards').lower()
 r['second_undo_erased_prefix']=not last.inner_text().startswith(prefix)
 r['unrelated_suggestion_intact']='ochre' in p.inner_text('#cards').lower()
 for i in range(2):
  p.keyboard.press('Control+Shift+z')
  p.wait_for_timeout(220)
  r['redo_review_first' if not i else 'redo_typing_second']=last.inner_text()==expected+(suffix if i else '') and 'terracotta' not in p.inner_text('#cards').lower() and 'ochre' in p.inner_text('#cards').lower()
if __name__=='__main__':run_suite('folio',run)

