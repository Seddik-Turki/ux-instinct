from check import *
# Recompute from recorded text. This viewer prepends a transient angle while focused.
f=out/'show2-sol-nudge.html'
for suffix in ['arrow','oblique']:
 dest=f.with_suffix('.'+suffix)
 orig=Path(str(dest)+'.initial')
 if not orig.exists():orig.write_bytes(dest.read_bytes())
 r=read(orig)
 assert r['source']==matches(f)['output']
 def a(k):return angles(f,r[k])
 if suffix=='arrow':
  first,start,once,held,undo,redo,final=map(a,['start','picked','once','held','undo','redo','typingView'])
  r.update(pick=equal(first,start),step=delta(start[0],once[0]),heldStep=delta(start[0],held[0]),neighbors=all(equal(start[1:],v[1:]) for v in (once,held,undo,redo)),grouped=not equal(start,held) and equal(undo,start) and equal(redo,held),typing=equal(final,redo) and r['text']=='Elm 34x6')
 else:
  for k in ['initial','orbit','picked','away','back','drop']:r[k]['angles']=a(k)
  s=a('orbit')
  r.update(grabDelta=delta(s[0],a('picked')[0]),movement=delta(s[0],a('away')[0]),isolated=all(equal(s[1:],a(k)[1:]) for k in ['picked','away','back','drop']),returnError=max(delta(s[0],a(k)[0]) for k in ['back','drop']))
  r['pass']=bool(r['orbited'] and r['movement']>2 and r['isolated'] and r['grabDelta']<=1 and r['returnError']<=1 and r['drift'] is not None and r['drift']<=4)
 dest.write_text(json.dumps(r))
 print(suffix,r.get('step'),r.get('movement'),r.get('pass'))
