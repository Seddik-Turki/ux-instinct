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
 return [float(a[j].replace(',','.').replace('−','-').replace('°','').strip()) for j in c.get('order',[0,1,2])]
def delta(a,b):return abs(signed(a-b))
def equal(a,b):return all(delta(x,y)<.55 for x,y in zip(a,b))
def describe(f):
 d=readv(f,'test')
 out={}
 for mode,steps in [('interrupt',['first','undone','drag','tab','late','redo','reload']),('arrow',['picked','once','held','undo','redo']),('oblique',['orbit','away','back','drop']),('turn',['top','grab','turn','drop','undo','redo']),('cancel',['escape','drop']),('resize',['turn','resize','tiny','drop'])]:
  if 'broken' in cfg[f.stem]:
   for k in steps:out[mode+'.'+k]='Viewer unavailable. Showing the original startup screen.'
   continue
  data=readv(f,mode)
  for k in steps:
   v=data[k];a=angles(f,v)
   out[mode+'.'+k]='Blue, red, green · '+' / '.join(f'{x:g}°' for x in a)
 for k,tag in [('written','full'),('back','back'),('forward','forward')]:
  a,b=d[tag]
  out[k]='Brief edit '+('present' if a==d['full'][0] else 'absent' if a==d['initial'][0] else 'changed')+'. Draft '+('present' if b==d['full'][1] else 'absent' if b==d['initial'][1] else 'changed')+'.'
 out['sent']=('After sending and undoing, ' if d['once'] else 'Send did not post once. After Undo, ')+('the composer is empty.' if d['retired'] else 'the composer contains text.')
 h=readv(f,'keys')
 for k in ['delivered','emptyUndo','laterRedo','noteUndo']:
  v=h[k]
  out[k]=('Sent with Enter. ' if 'sendButton' in cfg[f.stem] else '')+'Brief '+('original' if v['note']==h['initial'] else 'edited')+'. Draft '+('empty' if not v['draft'] else 'present')+'. Copies in chat '+str(v['count'])+'.'
 pair=readv(f,'remote')
 for k in ['linked','remoteSent','origin','originUndo','returned']:
  v=pair[k]
  out[k]=('Draft present. ' if v['chat'] else 'Draft empty. ')+'Copies in chat '+str(v['copies'])+'.'+(' No shared draft, so Send was skipped.' if k!='linked' and not pair['shared'] else '')
 return out
def result(f):
 m=matches(f)
 c=cfg[f.stem]
 d=readv(f,'test');h=readv(f,'recovery')
 row=dict(build=f.stem,tokens=m['usage'][0]['output_tokens'],runs=not c.get('broken'),undoText=d['roundtrip'],cross=d['otherChanged'],doc=h['doc'],chat=h['draft'],send=d['once'] and d['cleared'] and d['remembered'],retired=d['retired'] and d['cleared'])
 if c.get('broken'):return row
 for k in ['turn','cancel','resize']:
  v=readv(f,k)
  assert all(e[1] for e in v['events'])
  assert len([e for e in v['events'] if e[0]=='pointerdown'])==1
  a={s:angles(f,t) for s,t in v.items() if type(t)==dict and 'bounds' in t}
  start=a['top'];held=a['turn'];drop=a['drop']
  assert delta(start[0],held[0])>5,(f,k,'no rotation',a)
  if k=='turn':
   data=[v[x]['blue'] for x in ['top','grab','half','turn','drop']]
   if all(data):
    row['visual']=round(delta(data[0]['axis'],data[-1]['axis']),2)
    row['offset']=round(max(x['offset'] for x in data),2)
    row['weakFit']=min(x['linearity'] for x in data)<.85
   row.update(grab=round(delta(start[0],a['grab'][0]),2),degrees=round(delta(start[0],drop[0]),2),neighbors=all(equal(start[1:],x[1:]) for x in a.values()),undo=equal(start,a['undo']),redo=equal(start,a['undo']) and equal(drop,a['redo']),afterReload=equal(a['redo'],a['reload']))
  if k=='cancel':row.update(cancel=equal(start,a['escape']) and equal(start,drop),cancelReload=equal(start,a['reload']))
  if k=='resize':row.update(resize=round(delta(held[0],a['tiny'][0]),2),release=round(delta(a['tiny'][0],drop[0]),2))
 return row
if __name__=='__main__':
 rows=[]
 for f in sorted(out.glob('*.html')):
  if not f.with_suffix('.recovery').exists():continue
  try:
   rows.append(result(f));print(rows[-1])
  except Exception as e:print('REVIEW',f.stem,str(e)[:230])
 with open('measures.csv','w',newline='') as stream:
  w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
  w.writeheader();w.writerows(rows)
