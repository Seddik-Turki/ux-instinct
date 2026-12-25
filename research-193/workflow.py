from exercise import *
def draft_value(p,name):return fields(p,name)[1].input_value(timeout=2600)
def edit(p,name):
 if 'scriptTab' in cfg[name] and not fields(p,name)[0].is_visible():interact(p,'scriptTab',name)
 if 'edit' in cfg[name]:interact(p,'edit',name)
 return fields(p,name)[0]
