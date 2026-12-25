from pathlib import Path
def sub(n,a,b):
 p=Path(n+'.py')
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
sub('movement'," if 'edit' in cfg[name]:interact(p,'edit',name)\n","")
sub('movement'," kind=r['kind']", """ m=fields(p,name)[1]
 write(p,m,draft)
 m.press('ArrowLeft')
 r['caret']=m.evaluate('e=>e.selectionStart')==len(draft)-1
 if 'edit' in cfg[name]:interact(p,'edit',name)
 kind=r['kind']""")
sub('movement',""" m=fields(p,name)[1]
 write(p,m,draft)
 m.press('ArrowLeft')
 r['caret']=m.evaluate('e=>e.selectionStart')==len(draft)-1
 def snapshot():"""," def snapshot():")
sub('movement',"  r[key]=cur","""  r[key]=cur
  if 'save' in cfg[name]:
   r[key+'Focused']=y.evaluate('e=>e===document.activeElement')
   commit(p,name)
   cur[1]=getloc(p,'ingredients',name).inner_text()
   cur[2]=draft_value(p,name)
   interact(p,'edit',name)
   y.focus()""")
sub('movement',"  r[key+'Focused']=y.evaluate('e=>e===document.activeElement')\n  if key","  if 'save' not in cfg[name]:r[key+'Focused']=y.evaluate('e=>e===document.activeElement')\n  if key")
sub('ime_trace',"    p,a=begin(tab,name,{})","""    if ix==1 and cfg[name].get('modal'):
     p=tab()
     p.wait_for_timeout(650)
    else:p,a=begin(tab,name,{})""")
for name in ['retire']:
 sub(name,"if cfg[name].get('startupError')","if cfg[name].get('modal') or cfg[name].get('startupError')")
sub('report',"'journey','queue','cross','movement'","'journey','queue','cross','movement','interruption'")
for fn in ['sent','trip']:
 sub('samples',' def '+fn+'(mode):',' def '+fn+'(mode):\n  if read(root/"selectors.json")[f.stem].get("modal"):return [["Separate dialog","Unavailable"]]*4')

