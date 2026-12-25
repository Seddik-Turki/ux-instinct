from common import *
def samples(f):
 result={}
 for action in ['confirm','cancel']:
  r=read(Path(f.stem+'.'+action))
  assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'],(f.stem,action)
  def row(v):return [v['first'],v['second'],', '.join(v['stored']) or 'None']
  result[action]=[row(r[k]) for k in ['initial','pre','changed','end']]+[[r['reopen'],'Closed',', '.join(r['stored']) or 'None']]
 return result
