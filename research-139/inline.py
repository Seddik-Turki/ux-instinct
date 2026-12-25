from pathlib import Path
def sub(n,a,b):
 p=Path(n+'.py')
 s=p.read_text()
 assert a in s
 p.write_text(s.replace(a,b))
sub('movement'," y=getloc(p,'yield',name)"," if 'edit' in cfg[name]:interact(p,'edit',name)\n y=getloc(p,'yield',name)")
sub('workflow'," y=getloc(p,'yield',name)"," y=getloc(p,'yield',name)")
sub('workflow'," r['before']=measure()"," if 'edit' in cfg[name]:interact(p,'edit',name)\n r['before']=measure()")
sub('workflow'," r['changed']=all", """ if 'save' in cfg[name]:
  commit(p,name)
  r['after'][1]=getloc(p,'ingredients',name).inner_text()
 r['changed']=all""")
sub('ime_trace',"    t.press('Tab')","""    t.press('Tab')
    if ix==0 and 'save' in cfg[name]:
     interact(p,'save',name)
     r['saved']=any('港' in v for _,v in saved(p))""")
sub('ime_trace',"    r['recovered']","    if ix==0 and 'edit' in cfg[name]:interact(p,'edit',name)\n    r['recovered']")

