from common import *
def samples(f):
 m={}
 for k in ['online','offline','edit','keys','browser','queue','cross','interrupt','choose','rapid','stale','rundown','keyboardMove']:
  x=m[k]=read(f.with_suffix('.'+k))
  assert x['source']==sha(f.read_bytes()) and not x.get('errors') and not x.get('issue'),(f.name,k,x.get('issue'),x.get('errors'))
 def columns(a,b,fields):
  return [[str(m[t][k]) if m[t][k]!='' else 'Empty' for t in [a,b]] for k in fields]
 def ok(x):return 'Yes' if x else 'No'
 def pairs(k,labels,keys):return [[label,ok(m[k][key])] for label,key in zip(labels,keys)]
 q=m['queue']
 u=m['interrupt']
 st=m['stale']
 typed=read(f.with_suffix('.cycle'))
 assert all(not t.get('errors') and not t.get('issue') for t in typed.values())
 once=typed['once']['values']
 twice=typed['twice']['values']
 cycle=[['Iris 174','Iris 174'],[once[0] or 'Empty',twice[0] or 'Empty'],['Skipped',twice[1] or 'Empty'],[once[1] or 'Empty',twice[2] or 'Empty']]
 edge=read(f.with_suffix('.boundary'))['edge']
 assert not edge.get('errors') and not edge.get('issue')
 track=[['Varies',str(edge['steps'])],['Empty',edge['values'][-3] or 'Empty'],['Empty',edge['values'][-2] or 'Empty'],[edge['expected'],edge['values'][-1] or 'Empty']]
 d=m['rundown']
 steps=[[ok(d[k]['script']),ok(d[k]['draft'])] for k in ['before','after','opened']]+[[ok(d['changed']),ok(d['persisted'])]]
 key=m['keyboardMove']
 config=read(root/'selectors.json')[f.stem]
 method='Alt+Down' if config.get('keyseq')==['Alt+ArrowDown'] else 'Down' if config.get('keyseq')==['ArrowDown'] else 'Enter' if 'move' in config else 'None'
 keyboard=[[s,ok(key.get(k))] for s,k in zip(['Tab',method,'Focus','Reopen'],['reachable','moved','focus','persisted'])]
 inter=read(f.with_suffix('.interleave'))
 assert inter['source']==sha(f.read_bytes())
 for methodName in ['keys','browser']:assert not inter[methodName].get('issue') and not inter[methodName]['errors']
 def states(methodName):return [inter[methodName][s] for s in ['undoScript','undoChat','redoScript','redoChat']]
 fast=read(f.with_suffix('.fastclose'))
 assert fast['source']==sha(f.read_bytes())
 both=[fast[k] for k in ('0','1000')]
 assert all(not r.get('issue') and not r['errors'] for r in both)
 closes=[['Retake at 174']*2,[r['restored'] or 'Empty' for r in both],[ok(r['leaked']) for r in both],[r['elsewhere'] or 'Empty' for r in both]]
 return dict(fastclose=closes,interkeys=states('keys'),interbrowser=states('browser'),keyboard=keyboard,rundown=steps,edge=track,cycle=cycle,typing=columns('online','offline',['afterClick','afterKeys','final','count']),
 history=columns('keys','browser',['new','undo','again','redo']),
 choice=columns('rapid','choose',['value','focused','chat','first']),
 edits=pairs('edit',['Undo notes','Redo notes','After saving','Return'],['undo','redo','saved','back']),
 recovery=[['Same tab',ok(m['edit']['label'])],['Same tab',ok(m['edit']['draft'])],['Two tabs',ok(m['cross']['recipe'])],['Two tabs',ok(m['cross']['draft'])]],
 queue=[[q['held'] or 'Empty','Offline'],[q['nextDraft'] or 'Empty','Offline'],[q['after'] or 'Empty','Online'],[q['end'] or 'Empty',str(q['count'])+' sent']],
 close=[[str(u[k]['first'])+' / '+str(u[k]['second']),u[k]['draft'] or 'Empty'] for k in ['other','restart','final1','final2']],
 stale=[['Cuttings 305',st['inherited']],[st['first'],st['second']],[st['oldTab'],'Closed'],[st['elsewhere'] or 'Empty',st['final'] or 'Empty']])
