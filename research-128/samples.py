from common import *
def samples(f):
 if read(f.with_suffix('.dom'))['1280']['errors'] and f.stem=='show1-sol-nudge':
  return {key:[['Startup error','Unavailable']]*4 for key in ['keyboard','native','tabs','recipe','queue','arrows']}
 j=read(f.with_suffix('.journey'))
 q=read(f.with_suffix('.queue'))
 for row in [j,q]:assert not row.get('issue') and not row.get('errors'),f
 def kept(x):return 'Both' if x else 'Check result'
 result='Both' if j['reopen'] else 'Notes only' if j['methodRecovered'] else 'Draft only' if j['draftRecovered'] else 'Neither'
 t=read(f.with_suffix('.twotabs'))
 assert t['valid'] and not t.get('errors')
 def history(kind):
  from exercise import cfg
  if cfg[f.stem].get('modal'):return [['Separate dialog','Unavailable']]*4
  data=read(f.with_suffix('.'+kind))
  values=[data[('after' if kind=='history' else '')+str(i)] for i in range(4)]
  return [['Edited' if 'Pollen 864' in a else 'Original',b] for a,b in values]
 m=read(f.with_suffix('.movement'))
 def quantity(key):
  qty,ingredients,text=m[key]
  return [str(qty),text or 'Empty']
 return dict(arrows=[['Draft typed','Caret moved' if m['caret'] else 'Check caret'],quantity('ArrowUp'),quantity('ArrowDown'),['Scaled' if m['scaled'] else 'No scaling','Restored' if m['scaled'] and m['restored'] else 'Check result']],native=history('native'),keyboard=history('history'),tabs=[['Pollen 864' if a else 'Absent','Signal 419' if b else 'Empty'] for a,b in t['states']],recipe=[
 ['Notes edited',kept(j['retained'])],
 [str(j['before'][0])+' → '+str(j['after'][0]),kept(j['scaleKept'])],
 ['Back to first job',kept(j['back'])],
 ['Fresh tab',result]],queue=[
 [q['held'],'Offline'],[q['nextDraft'],'Offline'],[q['after'],'Reconnected'],[q['end'],str(q['count'])]])


