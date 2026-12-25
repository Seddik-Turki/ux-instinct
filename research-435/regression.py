from exercise import *
def run_regression(b):
 f=here/'cases/split.html'
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(750)
  data={}
  def snap(step):
   p.wait_for_timeout(630)
   data[step]=dict(texts=readall(p,name),angles=angles(p,name),messages=p.locator('#conversation').text_content().count('Order 56'))
  for k,s in [('label','Mint 11. '),('essay','Notes 12. ')]:insert(p,name,k,s)
  click(p,name,'save');snap('saved')
  for k,s in [('label','Copy 13. '),('essay','Notes 14. '),('chat','Order 56')]:insert(p,name,k,s)
  click(p,name,'send');p.wait_for_timeout(460)
  insert(p,name,'chat','Draft 57');ready(p);gesture(p,grips[name]['left']);snap('latest')
  click(p,name,'history');click(p,name,'restore');snap('restored')
  insert(p,name,'label','Local 15. ');snap('typed')
  for k in ['undoTyping','undoRestore','redoRestore','redoTyping']:
   p.keyboard.press('Control+z' if k.startswith('undo') else 'Control+Shift+z');snap(k)
  p.close();p=tab();p.wait_for_timeout(750);show(p,name,'chat');snap('reopen')
  Path('regression.json').write_text(json.dumps(data))
  def writing(step):return data[step]['texts'][:2]
  for step in data:print(step,[v[:10] for v in data[step]['texts']],data[step]['angles'],data[step]['messages'])
  assert not errors and writing('saved')==writing('restored')==writing('undoTyping')==writing('redoRestore')
  assert writing('latest')==writing('undoRestore') and writing('typed')==writing('redoTyping')==writing('reopen')
  assert writing('typed')!=writing('restored')!=writing('latest')
  assert data['latest']['angles']!=data['saved']['angles']
  assert all(v['angles']==data['latest']['angles'] and v['messages']==1 and v['texts'][2]=='Draft 57' for k,v in data.items() if k!='saved')
with browser() as b:run_regression(b)
