from common import *
def samples(f):
 result={}
 for action in ['confirm','cancel']:
  r=read(Path('repeat')/(f.stem+'.'+action))
  assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'],(f.stem,action)
  def row(v):return [v['first'],v['second'],', '.join(v['stored']) or 'None']
  result[action]=[row(r[k]) for k in ['initial','pre','changed','end']]+[[r['reopen'],'Closed',', '.join(r['stored']) or 'None']]
  if action=='confirm':result[action].append([r.get('selected','No alternate found'),'Closed','—'])
 history=read(f.with_suffix('.interleave'))
 assert history['source']==matches(f)['output']
 for mode in ['keys','browser']:
  r=history[mode]
  assert not r['errors'] and not r.get('issue'),(f.stem,r.get('issue'))
  if r.get('unsupported'):
   result[mode]=[['Modal editor','Unavailable','—'] for _ in range(5)]
   continue
  result[mode]=[[*r[k],('—' if k=='start' else 'Yes' if r[k+'Focus'] else 'No')] for k in ['start','undoScript','undoChat','redoScript','redoChat']]
 a=read(f.with_suffix('.again'))
 assert not a.get('issue') and not a['errors'] and a['source']==history['source']
 result['repeat']=[['Queue first',str(a['queued']),a['kept']],['Retype','—','Repeat 508'],['Queue again' if a['enabled'] else 'Disabled',str(a['again']),'—'],['Reconnect',str(a['live']),'—'],['Reopen',str(a['opened']),'—']]
 h=read(f.with_suffix('.handoff'))
 assert not h.get('issue') and not h['errors'] and h['source']==matches(f)['output']
 result['handoff']=[[h[k]['draft'],str(h[k]['copies']),'Yes' if h[k]['sent'] else 'No'] for k in ['before','typed','reopened','online','final']]
 return result
