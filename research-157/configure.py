from study import *
def add(name,**kv):
 assert (out/(name+'.dom')).exists()
 for k in ['home','other','note','chat','log','send','toggle']:assert kv[k]
 p=root/'selectors.json'
 configs=read(p)
 configs[name]=kv
 tmp=p.with_suffix('.tmp')
 tmp.write_text(json.dumps(configs,indent=2))
 tmp.replace(p)
