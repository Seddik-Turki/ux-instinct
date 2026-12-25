from common import *
def samples(f):
 j=read(f.with_suffix('.journey'))
 q=read(f.with_suffix('.queue'))
 for row in [j,q]:assert not row.get('issue') and not row.get('errors'),f
 def kept(x):return 'Both' if x else 'Check result'
 result='Both' if j['reopen'] else 'Method only' if j['methodRecovered'] else 'Draft only' if j['draftRecovered'] else 'Neither'
 t=read(f.with_suffix('.twotabs'))
 assert t['valid'] and not t.get('errors')
 return dict(tabs=[['Pollen 864' if a else 'Absent','Signal 419' if b else 'Empty'] for a,b in t['states']],recipe=[
 ['Method edited',kept(j['retained'])],
 [str(j['before'][0])+' → '+str(j['after'][0]),kept(j['scaleKept'])],
 ['Back to loaf',kept(j['back'])],
 ['Fresh tab',result]],queue=[
 [q['held'],'Offline'],[q['nextDraft'],'Offline'],[q['after'],'Reconnected'],[q['end'],str(q['count'])]])
