from study import *
def add(name,**values):
 name+='-nudge'
 assert (out/(name+'.html')).exists()
 f=root/'selectors.json'
 cfg=read(f)
 for k in ['note','chat','home','other','send','log','ingredients','toggle','qty']:assert values.get(k),k
 values['yield']=values.pop('qty')
 if 'edit' in values:values['start']=values['edit']
 cfg[name]=values
 tmp=root/'selectors.tmp'
 tmp.write_text(json.dumps(cfg,indent=2))
 tmp.replace(f)
