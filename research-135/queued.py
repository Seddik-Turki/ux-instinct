from exercise import *
later='Orchid 792'
def queue(tab,name,r):
 p=tab()
 p.wait_for_timeout(630)
 interact(p,'home',name)
 interact(p,'toggle',name)
 write(p,fields(p,name)[1],draft)
 if cfg[name].get('keyboardFallback'):
  r['keyboardFallback']=True
  getloc(p,'send',name).press('Enter')
  p.wait_for_timeout(430)
 else:interact(p,'send',name)
 p.wait_for_timeout(820)
 r['held']=fields(p,name)[1].input_value()
 r['queuedCount']=getloc(p,'log',name).inner_text().count(draft)
 t=fields(p,name)[1]
 t.click()
 t.press('Control+a')
 p.keyboard.insert_text(later)
 p.wait_for_timeout(1100)
 r['nextDraft']=fields(p,name)[1].input_value()
 for i in range(3):
  interact(p,'toggle',name)
  p.wait_for_timeout(840)
 r['after']=fields(p,name)[1].input_value()
 p.close()
 u=tab()
 u.wait_for_timeout(760)
 interact(u,'home',name)
 log=getloc(u,'log',name).inner_text()
 r['end']=fields(u,name)[1].input_value()
 r['count']=log.count(draft)
 r['leaked']=later in log
 r['protected']=r['end']==r['after']==r['nextDraft']==later and not r['leaked'] and r['count']==1



