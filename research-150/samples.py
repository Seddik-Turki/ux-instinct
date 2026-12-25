from common import *
def samples(f):
 if read(root/'selectors.json')[f.stem].get('startupError'):
  return {key:[['Startup error','Unavailable']]*4 for key in ['keyboard','native','tabs','recipe','queue','arrows','size','ime','phone','sentKey','sentNative','roundKey','roundNative','interrupt','sequential','chatundo','stale','continuity']}
 j=read(f.with_suffix('.journey'))
 q=read(f.with_suffix('.queue'))
 for row in [j,q]:assert not row.get('issue') and not row.get('errors'),f
 def kept(x):return 'Both' if x else 'Check result'
 result='Both' if j['reopen'] else 'Care only' if j['methodRecovered'] else 'Draft only' if j['draftRecovered'] else 'Neither'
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
  if read(root/"selectors.json")[f.stem].get("modal"):return [["Separate dialog","Unavailable"]]*4
  r=read(f.with_suffix('.sent'+mode))
  assert not r.get('issue') and not r['errors']
  return [['Edited' if a.startswith('Pollen 864') else 'Original',b or 'Empty'] for a,b in [r[k] for k in ['undo1','undo2','redo','undoNote']]]
 def trip(mode):
  if read(root/"selectors.json")[f.stem].get("modal"):return [["Separate dialog","Unavailable"]]*4
  r=read(f.with_suffix('.round'+mode))
  assert not r.get('issue') and not r['errors']
  return [['Edited' if r[k][0]==r['new'][0] else 'Changed',r[k][1] or 'Empty'] for k in ['new','undo1','redo','undoNote']]
 u=read(f.with_suffix('.interruption'))
 def checkpoint(k):
  return [str(u[k]['first'])+' / '+str(u[k]['second']),u[k]['draft'] or 'Empty'] if k in u else ['Unavailable','Unavailable']
 s=read(f.with_suffix('.sequential'))
 assert not s.get('issue') and not s['errors']
 seq=[['Undo and redo',kept(s['undo'] and s['redo'])],['Save care',kept(s['saved'])],['Increase by one',kept(s['changed'])],['Reopen', 'All four' if s['reopen'] else 'Missing '+', '.join(k for k in ['draft','instructions','price','quantity'] if not s[k])]]
 ch=read(f.with_suffix('.chatundo'))
 assert not any(ch[k].get('issue') or ch[k].get('errors') for k in ['keys','browser'])
 chat=[[ch[k][step] or 'Empty' for k in ['keys','browser']] for step in ['new','undo','again','redo']]
 st=read(f.with_suffix('.stale'))
 assert not st.get('issue') and not st['errors']
 stale=[['Cuttings 305',st['inherited']],[st['first'],st['second']],[st['oldTab'],'Closed'],[st['elsewhere'] or 'Empty',st['final'] or 'Empty']]
 cc=read(f.with_suffix('.continuity'))
 assert all(not cc[k].get('issue') and not cc[k].get('errors') for k in ['online','offline'])
 def follow(k):
  v=cc[k]
  return ['Ready' if v['focus'] else 'Elsewhere',v['afterKeys'] or 'Empty',v['final'] or 'Empty',str(v['count'])+' sent']
 rapid=read(f.with_suffix('.rapid'))
 def now(k):
  rr=rapid[k]
  assert not rr.get('issue') and not rr['errors']
  return [rr['value'] or 'Empty','In field' if rr['focused'] else 'Elsewhere',rr['chat'] or 'Empty',str(rr['first'])+' sent'+(' and leaked' if rr['leak'] else '')]
 return dict(rapid=list(map(list,zip(now('rapid'),now('care')))),continuity=list(map(list,zip(follow('online'),follow('offline')))),stale=stale,chatundo=chat,sequential=seq,interrupt=[checkpoint(k) for k in ['other','restart','final1','final2']],roundKey=trip('shortcut'),roundNative=trip('browser'),ime=ime,phone=phone,sentKey=sent('shortcut'),sentNative=sent('browser'),size=stamps,arrows=[['Draft typed','Caret moved' if m['caret'] else 'Check caret'],quantity('ArrowUp'),quantity('ArrowDown'),['Scaled' if m['scaled'] else 'No scaling','Restored' if m['scaled'] and m['restored'] else 'Check result']],native=history('native'),keyboard=history('history'),tabs=[['Pollen 864' if a else 'Absent','Signal 419' if b else 'Empty'] for a,b in t['states']],recipe=[
 ['Care edited',kept(j['retained'])],
 [str(j['before'][0])+' → '+str(j['after'][0]),kept(j['scaleKept'])],
 ['Back to first batch',kept(j['back'])],
 ['Fresh tab',result]],queue=[
 [q['held'],'Offline'],[q['nextDraft'],'Offline'],[q['after'],'Reconnected'],[q['end'],str(q['count'])]])



