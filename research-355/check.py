from workflow import *
from geometry import *
def readv(f,k):
 d=read(f.with_suffix('.'+k))
 assert d['source']==matches(f)['output'] and not d['errors'] and not d.get('issue'),(f,k,d.get('issue'),d.get('errors'))
 return d
def angles(f,v):
 c=cfg[f.stem]
 if c.get('read')=='degrees':a=v['degrees']
 else:
  a=[x[2] for x in v['inputs'] if x[1]==c.get('read','range')]
  if len(a)!=3:a=v['degrees']
 assert len(a)>=3,(f,a)
 return [float(a[j].replace(',','.').replace('âˆ’','-').replace('Â°','').strip()) for j in c.get('order',[0,1,2])]
def delta(a,b):return abs(signed(a-b))
def equal(a,b):return all(delta(x,y)<.55 for x,y in zip(a,b))
def describe(f):
 d=readv(f,'test')
 out={}
 for mode,steps in []:
  if 'broken' in cfg[f.stem]:
   for k in steps:out[mode+'.'+k]='Viewer unavailable. Showing the original startup screen.'
   continue
  data=readv(f,mode)
  for k in steps:
   v=data[k];a=angles(f,v)
   out[mode+'.'+k]='Cobalt, terracotta, sage · '+' / '.join(f'{x:g}°' for x in a)
 for k,tag in [('written','full'),('back','back'),('forward','forward')]:
  a,b=d[tag]
  out[k]='Manuscript edit '+('present' if a==d['full'][0] else 'absent' if a==d['initial'][0] else 'changed')+'. Draft '+('present' if b==d['full'][1] else 'absent' if b==d['initial'][1] else 'changed')+'.'
 out['sent']=('After sending and undoing, ' if d['once'] else 'Send did not post once. After Undo, ')+('the composer is empty.' if d['retired'] else 'the composer contains text.')
 data=readv(f,'switch')
 for k in ['first', 'second', 'editedSecond', 'homeAgain', 'homeReload', 'otherReload']:
  v=data[k];out[k]='Manuscript edit '+('1' if 'Quartz 628' in v['note'] else '2' if 'Basalt 482' in v['note'] else 'absent')+'. Chat draft '+('1' if 'Cotton 429' in v['chat'] else '2' if 'Linen 925' in v['chat'] else 'absent')+'.'
 data=readv(f,'queue')
 for k in ['offlineDraft', 'queued', 'checkOther', 'afterClose', 'onlineAgain']:
  v=data[k];out[k]='Copies in conversation '+str(v['count'])+'. Composer '+('empty' if not v['chat'] else 'contains later draft' if 'Birch 493' in v['chat'] else 'contains text')+'.'

 for k in ['close-note','close-chat']:
  v=readv(f,k)
  out[k]='After immediate close, '+('final edit restored.' if v['exact'] else 'earlier text restored.' if v['stale'] else 'initial text restored.' if v['missing'] else 'content changed.')
 data=readv(f,'delivery')
 for k in ['enqueued','reconnect1','reconnect2','checkReload','repeatMessage']:
  v=data[k]
  out[k]='Copies in conversation '+str(v['count'])+'. '+('Later draft present.' if v['draft']=='Agate 236' else 'Composer empty.' if not v['draft'] else 'Draft changed.')
 v=readv(f,'place')
 for k in ['lineBefore','lineReturn','lineFocus']:
  x=v[k]
  scroll=max([item[1] for item in x['scroll']]+[x['outer']])
  out[k]=('Selection '+str(x.get('a'))+'–'+str(x.get('b')) if x.get('word') else 'No selection')+'. Scroll offset '+str(scroll)+' px.'
 return out
