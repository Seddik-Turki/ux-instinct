from study import *
name=sys.argv[1]
keys='note chat log toggle home other send yield ingredients plus start'.split()
values=sys.argv[2:]
assert len(values) in [9,10,11]
cfg=read(root/'selectors.json')
cfg[name]={k:v for k,v in zip(keys,values) if v and v!='-'}
(root/'selectors.json').write_text(json.dumps(cfg,indent=2))



