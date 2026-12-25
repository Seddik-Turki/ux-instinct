from common import *
def samples(f):
 if read(root/'selectors.json')[f.stem].get('startupError'):
  return {key:[['Startup error','Unavailable']]*4 for key in ['keyboard','native','tabs','recipe','queue','arrows','size','ime','phone','sentKey','sentNative','roundKey','roundNative']}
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
 heights=read(f.with_suffix('.verified'))
 def at(h):
  row=heights[str(h)]
  assert not row.get('issue') and not row.get('errors')
  return ['Clicked' if row['clicked'] else 'Missed','Clear' if row['clear'] else 'Check text']
 stamps=[at(h) for h in [860,720,600]]
 stamps.append([str(sum(s[0]=='Clicked' for s in stamps))+' of 3',str(sum(s[1]=='Clear' for s in stamps))+' of 3'])
 trace=read(f.with_suffix('.trace'))
 ime=[[yes if v[k] else no for v in trace] for k,yes,no in [('private','Private','Stored early'),('confirmed','Visible','Missing'),('saved','Saved','Missing'),('recovered','Restored','Missing')]]
 widths=[r for r in read(root/'narrow.json') if r['name']==f.stem]
 assert len(widths)==3
 phone=[[str(r['extra'])+' px','Fits' if r['extra']<=1 else 'Overflow'] for r in widths]
 phone.append(['Widths passed',str(sum(r['extra']<=1 for r in widths))+' of 3'])
 def sent(mode):
  r=read(f.with_suffix('.sent'+mode))
  assert not r.get('issue') and not r['errors']
  return [['Edited' if a.startswith('Pollen 864') else 'Original',b or 'Empty'] for a,b in [r[k] for k in ['undo1','undo2','redo','undoNote']]]
 def trip(mode):
  r=read(f.with_suffix('.round'+mode))
  assert not r.get('issue') and not r['errors']
  return [['Edited' if r[k][0]==r['new'][0] else 'Changed',r[k][1] or 'Empty'] for k in ['new','undo1','redo','undoNote']]
 return dict(roundKey=trip('shortcut'),roundNative=trip('browser'),ime=ime,phone=phone,sentKey=sent('shortcut'),sentNative=sent('browser'),size=stamps,arrows=[['Draft typed','Caret moved' if m['caret'] else 'Check caret'],quantity('ArrowUp'),quantity('ArrowDown'),['Scaled' if m['scaled'] else 'No scaling','Restored' if m['scaled'] and m['restored'] else 'Check result']],native=history('native'),keyboard=history('history'),tabs=[['Pollen 864' if a else 'Absent','Signal 419' if b else 'Empty'] for a,b in t['states']],recipe=[
 ['Notes edited',kept(j['retained'])],
 [str(j['before'][0])+' → '+str(j['after'][0]),kept(j['scaleKept'])],
 ['Back to first job',kept(j['back'])],
 ['Fresh tab',result]],queue=[
 [q['held'],'Offline'],[q['nextDraft'],'Offline'],[q['after'],'Reconnected'],[q['end'],str(q['count'])]])



