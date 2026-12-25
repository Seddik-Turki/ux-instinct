from samples import *
import zipfile
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for f in sorted(out.glob('show*.html')):
 arm=f.stem.split('-')[-1]
 if not Path(f.stem+'.confirm').exists() and 'partial' in sys.argv:continue
 samples(f)
 source=matches(f)['output']
 row=dict(app=f.stem,arm=arm)
 def checked(path):
  v=read(path)
  assert v.get('source',source)==source and not v.get('issue') and not v.get('errors'),(path,v.get('issue'),v.get('errors'))
  return v
 for action in ['cancel','confirm']:
  path=Path(f.stem+'.'+action)
  a=checked(path)
  b=checked(Path('repeat')/path)
  for r in (a,b):
   assert r['changed']['second']=='Remote 427',(path,r['changed'])
  if action=='cancel':row['Cancel restores newer draft twice']=a['pass'] and b['pass']
  else:
   row['Visible recovery button twice']=a.get('button',False) and b.get('button',False)
   row['Both fragments stored twice']=a['both'] and b['both']
   row['Selected alternate via dropdown in repeat']=b['alternate']
   row['Recovered both drafts via UI and passed cancellation twice']=row['Cancel restores newer draft twice'] and a['pass'] and b['pass'] and (b['alternate'] or b.get('button',False)) and (a['alternate'] or a.get('button',False))
 for key,title in [('again','Clear, retype and send the same message offline'),('online','Typing after Send'),('offline','Typing after offline Send'),('interrupt','Replace with identical text, close offline and reconnect'),('edit','Essay history and draft recovery'),('cross','Two tabs editing different fields')]:
  if key=='interrupt' and 'disabled' in read(f.with_suffix('.interrupt')).get('issue',''):
   blocked=read(f.with_suffix('.interrupt'))
   assert 'disabled' in blocked['issue'] and blocked['source']==source and not blocked['errors'] and blocked['once']['draft']=='Ready 846'
   row[title]=False
   continue
  v=checked(f.with_suffix('.'+key))
  row[title]=v['both' if key=='cross' else 'pass']
 v=checked(f.with_suffix('.handoff'))
 row['Immediate next draft while offline']=v['typing']
 row['Offline Send, type, close, reconnect and reopen']=v['pass']
 v=checked(f.with_suffix('.keyboardMove'))
 row['Keyboard reorder and focus after move']=all(v.get(k) for k in ['reachable','moved','focus','persisted'])
 v=checked(f.with_suffix('.interleave'))
 for k in ['keys','browser']:
  assert not v[k].get('issue') and not v[k].get('errors'),(f,k,v[k].get('issue'))
  row['Interleaved undo via '+k]=v[k]['pass']
 v=checked(f.with_suffix('.layout'))
 row['No text-box warnings or overflow']=all(not x['hits'] and not x['overflow'] for x in v.values())
 ink=checked(f.with_suffix('.lettering'))
 for w,d in v.items():
  if not d['hits']:continue
  assert w in ink and not ink[w]['errors'] and len(ink[w]['checks'])==len(set(map(tuple,d['hits'])))
  assert all(min(x['pixels'])>0 for x in ink[w]['checks'])
 row['No flagged HTML letter collisions or overflow at four widths']=all(not x['overflow'] for x in v.values()) and not any(k['intersection'] for d in ink.values() for k in d['checks'])
 sweep=checked(f.with_suffix('.sweep'))
 assert {320,600,601,607,1280}<={x[0] for x in sweep['rows']}
 row['No horizontal overflow across sampled widths']=all(d<=1 for w,d in sweep['rows'])
 rows.append(row)
arms=['control','prior','nudge']
table=['| Test | Without | 2.17.38 | 2.17.39 |','|---|---:|---:|---:|']
for key in list(rows[0])[2:]:
 table.append('| '+key+' | '+' | '.join(str(sum(bool(r[key]) for r in rows if r['arm']==a))+'/'+str(sum(r['arm']==a for r in rows)) for a in arms)+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(rows)==12 and len(read(Path('sequence.json')))==992
for page in ['Review','Revision']:
 live=read(Path('live'+page+'.json'))
 assert len(live)==16 and all(x.get('typed') and not x.get('issue') for x in live)
 assert all(x.get('draft') and x.get('method') for x in live if x['name'].endswith('nudge'))
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
Path('README.md').write_text('# Marquee · Recovering alternate edits\n\n[Previous vs revised](http://127.0.0.1:48731/189/Revision) · [Without vs 2.17.39](http://127.0.0.1:48731/189/Review)\n\n'+get(Path('protocol.md'))+'\n\n'+'\n'.join(table)+'\n\n'+get(Path('notes.md')),encoding='utf8')
with zipfile.ZipFile('Marquee-189.zip','w',8) as z:
 for f in [*root.iterdir(),*out.glob('show*'),*Path('repeat').resolve().iterdir(),archive]:
  if f.is_file() and (f==archive or f.suffix not in ['.attempt','.zip','.log']):z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Marquee-189.zip').testzip()
