from real import *
def doc(p,i):
 p.locator('#entries button').nth(i).click()
 p.wait_for_timeout(110)
def paras(p):return p.locator('p.copy')
def insert(p,target,text):
 target.focus()
 target.press('Control+End')
 p.keyboard.insert_text(text)
def decision(p,r):
 doc(p,0)
 def state():
  p.wait_for_timeout(100)
  content=paras(p).all_inner_texts()
  cards=p.locator('#cards').inner_text().lower()
  return content[0],content[-1],'terracotta' in cards,'ochre' in cards
 baseline=state()
 assert baseline[2] and baseline[3] and 'red clay' in baseline[1].lower(),baseline[2:]
 card=p.locator('#cards .card').filter(has_text=re.compile('terracotta',re.I)).first
 card.get_by_role('button',name=re.compile('accept',re.I)).click()
 after=state()
 r['target']=after[0]==baseline[0] and after[1]==re.sub('red clay','terracotta',baseline[1],count=1,flags=re.I)
 r['status']=not after[2] and after[3]
 r['focus_after_choice']=p.evaluate('document.activeElement.tagName')
 p.keyboard.press('Control+z')
 undo=state()
 r['undo_text']=undo[:2]==baseline[:2]
 r['undo_proposal']=undo[2:]==baseline[2:]
 r['redo']=None
 if undo==baseline:
  p.keyboard.press('Control+Shift+z')
  r['redo']=state()==after
 else:
  r['redo']=False
 button=p.get_by_role('button',name=re.compile(r'\bUndo\b',re.I))
 r['undo_button']=None
 if button.count() and button.first.is_visible() and button.first.is_enabled() and state()==after:
  button.first.click()
  r['undo_button']=state()==baseline
  redo=p.get_by_role('button',name=re.compile(r'\bRedo\b',re.I))
  if redo.count() and redo.first.is_visible() and redo.first.is_enabled():
   redo.first.click()
   r['redo_button']=state()==after
def run(tab,r):
 p=tab()
 try:decision(p,r)
 except Exception as e:r['decision_inconclusive']=str(e)[:180]
 doc(p,1)
 body=paras(p).first
 before=body.inner_text()
 insert(p,body,' Ember 713')
 r['typed']=body.inner_text()==before+' Ember 713'
 p.keyboard.press('Control+z')
 p.wait_for_timeout(180)
 r['typing_undo']=r['typed'] and body.inner_text()==before
 insert(p,body,' Azure 962')
 doc(p,2)
 r['wrong_article']='Azure 962' in paras(p).first.inner_text()
 insert(p,paras(p).first,' Lilac 385')
 doc(p,1)
 r['switch']='Azure 962' in paras(p).first.inner_text()
 p.wait_for_timeout(850)
 p.reload()
 for n,marker in [(1,'Azure 962'),(2,'Lilac 385')]:
  doc(p,n)
  r['reopened_'+str(n)]=marker in paras(p).first.inner_text()
 p.evaluate("""()=>{Storage.prototype.setItem=()=>{throw new DOMException("Test only","QuotaExceededError")}}""")
 insert(p,paras(p).first,' Cedar 438')
 p.wait_for_timeout(800)
 r['failure_input']='Cedar 438' in paras(p).first.inner_text()
 r['failure_status']=p.locator('#status').first.inner_text() if p.locator('#status').count() else None
 doc(p,1)
 doc(p,2)
 r['failure_after_switch']='Cedar 438' in paras(p).first.inner_text()
if __name__=='__main__':run_suite('folio',run)


