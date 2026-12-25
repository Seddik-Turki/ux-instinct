from transfer import *
def samples(f):
 if f.stem=='show1-astra-nudge':
  meta=matches(f)
  for w in [390,1280]:
   d=read(f.with_suffix('.'+str(w)))
   assert d['source']==meta['output'] and any('non-simple parameter' in e for e in d['errors'])
  shape=samples(out/'show1-astra-prior.html')
  return {k:[['Startup error','—','—'] for _ in v] for k,v in shape.items()}
 result={}
 for rep in ['one','two']:
  for mode in modes:
   r=read(here/(f.stem+'.'+rep+'.'+mode))
   assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'] and len(r['steps'])==8,(f,mode)
   result[rep+mode]=r['steps']
 r=read(f.with_suffix('.handoff'))
 assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors']
 result['handoff']=[[r[k]['draft'],str(r[k]['copies']),'Yes' if r[k]['sent'] else 'No'] for k in ['before','typed','reopened','online','final']]
 for method in ['handoff2','handoff3','handoffWait']:
  extra=read(f.with_suffix('.'+method))
  assert extra['source']==matches(f)['output'] and not extra.get('issue') and not extra['errors']
  result[method]=[[extra[k]['draft'],str(extra[k]['copies']),'Yes' if extra[k]['sent'] else 'No'] for k in ['before','typed','reopened','online','final']]
 d=read(here/(f.stem+'.departure'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'] and len(d['steps'])==6,(f.name,d.get('issue'))
 result['departure']=[[ch,txt,num+' / '+saved] for ch,txt,num,saved in d['steps']]
 for mode in modes:
  t=read(here/'revisit'/(f.stem+'.'+mode))
  assert t['source']==matches(f)['output'] and not t.get('issue') and not t['errors'] and len(t['steps'])==8,(f.name,mode,t.get('issue'))
  result['visit'+mode]=t['steps']
 d=read(f.with_suffix('.interleave'))
 assert d['source']==matches(f)['output']
 for mode in ['keys','browser']:
  r=d[mode]
  assert not r.get('issue') and not r['errors'],(f.name,mode,r.get('issue'))
  if r.get('unsupported'):result['mixed'+mode]=[['Separate UI','—','—']]*5
  else:result['mixed'+mode]=[[*r[k],'—' if k=='start' else 'Yes' if r[k+'Focus'] else 'No'] for k in ['start','undoScript','undoChat','redoScript','redoChat']]
 d=read(f.with_suffix('.unfinished'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'] and len(d['steps'])==4,(f.name,d.get('issue'))
 result['unfinished']=d['steps']
 for key in ['chatfirst','editorfirst']:
  d=read(f.with_suffix('.'+key))
  assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'] and len(d['steps'])==6,(f.name,d.get('issue'))
  result[key]=d['steps']
 for method in ['sentkeys','sentbrowser']:
  r=read(f.with_suffix('.'+method))
  assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'] and len(r['steps'])==6
  result[method]=r['steps']
 for status in ['offline','online']:
  d=read(root/'pending'/(f.stem+'.'+status))
  assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
  result['pending'+status]=[[d[k]['value'],str(d[k]['copies']),('Yes' if d['timers']['seen'] else 'No')] for k in ['clicked','pending','settled','reopened']]
 d=read(f.with_suffix('.intentional'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
 result['intentional']=[[v,str(n),'Yes' if leaked else 'No'] for v,n,leaked in [d[k] for k in ['once','twice','online','again','reopen']]]
 return result
