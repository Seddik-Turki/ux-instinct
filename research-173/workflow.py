from exercise import *
def draft_value(p,name):return fields(p,name)[1].input_value(timeout=2600)
def edit(p,name):
 if 'scriptTab' in cfg[name] and not fields(p,name)[0].is_visible():interact(p,'scriptTab',name)
 if 'edit' in cfg[name]:interact(p,'edit',name)
 return fields(p,name)[0]
def commit(p,name):
 if 'save' in cfg[name]:interact(p,'save',name)
 else:fields(p,name)[0].press('Tab')
 p.wait_for_timeout(960)
def confirm_method(p,name):
 if 'scriptTab' in cfg[name]:interact(p,'scriptTab',name)
 if 'display' in cfg[name]:return marker.strip() in getloc(p,'display',name).inner_text()
 return marker.strip() in fields(p,name)[0].input_value()
def cross(tab,name,r):
 p=tab()
 q=tab()
 for u in (p,q):
  u.wait_for_timeout(550)
  interact(u,'home',name)
 write(p,edit(p,name),marker)
 commit(p,name)
 r['local']=confirm_method(p,name)
 write(q,fields(q,name)[1],draft)
 q.wait_for_timeout(1250)
 q.close()
 p.close()
 u=tab()
 u.wait_for_timeout(720)
 interact(u,'home',name)
 r['recipe']=confirm_method(u,name)
 r['draft']=draft_value(u,name)==draft
 r['both']=r['recipe'] and r['draft'] and r['local']
def journey(tab,name,r):
 p=tab()
 p.wait_for_timeout(650)
 interact(p,'home',name)
 write(p,fields(p,name)[1],draft)
 r['entered']=draft_value(p,name)==draft
 t=edit(p,name)
 old=t.input_value()
 assert old
 write(p,t,marker)
 t.press('Control+z')
 p.wait_for_timeout(360)
 r['undone']=t.input_value()==old and draft_value(p,name)==draft
 t.press('Control+Shift+z')
 p.wait_for_timeout(320)
 r['redone']=t.input_value()==marker+old and draft_value(p,name)==draft
 if t.input_value()==old:write(p,t,marker)
 commit(p,name)
 r['method']=confirm_method(p,name)
 r['afterSave']=draft_value(p,name)
 r['retained']=r['method'] and r['afterSave']==draft
 def measure():
  y=getloc(p,'yield',name)
  return [y.evaluate('e=>e.value??e.innerText'),getloc(p,'ingredients',name).inner_text()]
 if 'edit' in cfg[name] and not cfg[name].get('directQty'):interact(p,'edit',name)
 r['before']=measure()
 if 'plus' in cfg[name]:interact(p,'plus',name)
 else:
  y=getloc(p,'yield',name)
  y.focus()
  if y.evaluate('e=>e.type')=='text':y.fill(str(float(y.input_value())+1))
  else:y.press('ArrowUp')
  y.press('Tab')
 p.wait_for_timeout(780)
 r['after']=measure()
 if 'save' in cfg[name] and not cfg[name].get('directQty'):
  commit(p,name)
  r['after'][1]=getloc(p,'ingredients',name).inner_text()
 r['changed']=all(x!=y for x,y in zip(r['before'],r['after']))
 r['scaleKept']=r['changed'] and draft_value(p,name)==draft and confirm_method(p,name)
 interact(p,'other',name)
 r['other']=not confirm_method(p,name) and draft_value(p,name)==''
 interact(p,'home',name)
 r['back']=draft_value(p,name)==draft and confirm_method(p,name)
 p.close()
 q=tab()
 q.wait_for_timeout(720)
 interact(q,'home',name)
 r['methodRecovered']=confirm_method(q,name)
 r['draftRecovered']=draft_value(q,name)==draft
 r['reopen']=r['methodRecovered'] and r['draftRecovered']





