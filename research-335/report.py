from common import *
import statistics,math
rows=[]
for f in sorted(out.glob('show*.html')):
 meta=matches(f)
 assert (not meta['hint'])==(meta['arm']=='control')
 row=dict(build=f.stem,output=meta['usage'][0]['output_tokens'],commands=len(meta['traces']))
 for k in ['pick','cancel','same','resize','trial','offline']:
  file=f.with_suffix('.'+k)
  if not file.exists():
   row[k]='pending'
   continue
  d=read(file)
  assert d['source']==meta['output']
  if d.get('issue') or d['errors']:
   row[k]=str(d.get('issue') or d['errors'])[:80];continue
  if k=='pick':
   row['arrow']=d['nudge']
   row['arrowHistory']=d['undo'] and d['redo']
  if k=='cancel':row['escape']=d['restored'] if d['moved'] else 'no drag'
  if k in ['same','resize']:
   row[k]=round(d['step'],3) if d['turned'] and d['moved'] else 'check drag'
   if k=='resize':
    row['dragHistory']=d['undo'] and d['redo']
    row['saved']=d['persist']
    row['stable']=d['kept'] and isinstance(row['same'],float) and d['step']<=max(.15,2*row['same'])
  if k=='trial':
   row['typing']=all(d[key] for key in ('scriptSafe','scriptTyped','chatSafe','chatTyped'))
   for key in ['scriptReturn','chatReturn','otherClean','switched']:row[key]=d[key]
  if k=='offline':
   row['newDraft']=d['reloaded']
   row['oneMessage']=d['count']==d['history']==1
 for w in [320,390,600,768,1280]:
  if f.with_suffix('.'+str(w)).exists():
   d=read(f.with_suffix('.'+str(w)))
   assert d['source']==meta['output']
   row['fit'+str(w)]=not(d['layout']['hits'] or d['layout']['overflow'] or d['errors'])
 rows.append(row)
if rows:
 with open('measures.csv','w',newline='') as stream:
  fields=list(dict.fromkeys(k for row in rows for k in row))
  writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader();writer.writerows(rows)
 print(Path('measures.csv').read_text())
