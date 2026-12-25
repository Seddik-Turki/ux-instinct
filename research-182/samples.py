from common import *
def samples(f):
 result={}
 for kind in ['chat','notes']:
  for action in ['confirm','cancel']:
   r=read(Path('measured')/(f.stem+'.'+kind+'.'+action))
   assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'],(f.stem,kind,action,r.get('issue'))
   flag=lambda k:'Found' if r[k] else 'Not found'
   result[kind+action]=[[r['base'],'—'],[r['composing'],flag('leak')],[r['ended'],flag('afterLeak')],[r['reopen'],'—']]
 return result
