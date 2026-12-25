from check import *
seqs={'arrows':'start pick tap hold undo undoAgain redo','escape':'start drag interrupt release reload','blur':'start drag interrupt release reload','boundary':'edition latest restored typed undoTyping undoEdition redoEdition redoTyping'}
seqs={k:v.split() for k,v in seqs.items()}
seqs['vertical']=seqs['arrows']
def inspect_trial(f,m):
 path=dest/(f.stem+'.'+m+'.json')
 if not path.exists():return None
 r=read(path)
 assert r['source']==matches(f)['output'] and not r['errors']
 if r.get('unavailable'):return None
 for k in seqs[m]:assert r[k]['sha']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
 return r
def report(n):
 f=out/(n+'.html')
 row=dict(app=n)
 for m,steps in seqs.items():
  r=inspect_trial(f,m)
  if not r:continue
  v=[r[k]['angles'] for k in steps]
  if m in ('arrows','vertical'):
   start,pick,tap,hold,undo,again,redo=v
   i=cfg[n].get('idx',0)
   row[m+'Tap']=pick==start and tap[i]!=start[i] and tap[1-i]==start[1-i]
   row[m+'HeldUndo']=row[m+'Tap'] and hold[i]!=tap[i] and hold[1-i]==start[1-i] and [undo,again,redo]==[tap,start,tap]
  elif m in ('escape','blur'):
   if m=='blur':assert r['defocused']
   row[m+'Drag']=v[0]!=v[1]
   row[m+'Cancel']=row[m+'Drag'] and all(a==v[0] for a in v[2:])
  else:
   edition,latest,restored,typed,local,both,reapply,again=[r[k]['values'][:2] for k in steps]
   assert all('71.' in x for x in edition) and all('83.' in x for x in latest) and '37.' in typed[0]
   row['restored']=edition==restored
   row['editionCycle']=row['restored'] and [local,both,reapply,again]==[edition,latest,edition,typed]
   if cfg[n].get('shared'):
    if row['restored'] and local[0]==edition[0] and both[0]==latest[0] and reapply[0]==edition[0] and again[0]==typed[0]:
     row['editionCycle']=None
   row['otherState']=all(r[k]['sent']==1 and r[k]['values'][2]=='Review 94.' and r[k]['angles']==v[1] for k in steps[1:])
 return row
if __name__=='__main__':
 rows=[report(n) for n in cfg]
 with open('secondary.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 print(rows)



