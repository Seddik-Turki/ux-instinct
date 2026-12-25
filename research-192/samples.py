from transfer import *
def samples(f):
 result={}
 for rep in ['one','two']:
  for mode in modes:
   r=read(here/(f.stem+'.'+rep+'.'+mode))
   assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'] and len(r['steps'])==8,(f,mode)
   result[rep+mode]=r['steps']
 for mode in ['detail.chatkeys','detail.chatbrowser','type.chatkeys']:
  r=read(here/(f.stem+'.'+mode))
  assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'] and len(r['detail'])==8
  result[mode.replace('.','')]=[[s[0],d['prefix'] or 'Empty',s[2]] for s,d in zip(r['steps'],r['detail'])]
 return result
