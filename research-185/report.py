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
   row['Both fragments stored twice']=a['both'] and b['both']
   row['Recovered alternate in repeat']=b['alternate']
   row['Conflict recovery']=row['Cancel restores newer draft twice'] and a['pass'] and b['pass'] and b['alternate'] and (arm!='nudge' or a['alternate'])
 for key,title in [('online','Typing after Send'),('offline','Typing after offline Send'),('interrupt','Offline close and reconnect'),('edit','Notes history and draft recovery'),('cross','Two tabs editing different fields')]:
  v=checked(f.with_suffix('.'+key))
  row[title]=v['both' if key=='cross' else 'pass']
 v=checked(f.with_suffix('.keyboardMove'))
 row['Keyboard reorder and focus after move']=all(v.get(k) for k in ['reachable','moved','focus','persisted'])
 v=checked(f.with_suffix('.interleave'))
 for k in ['keys','browser']:
  assert not v[k].get('issue') and not v[k].get('errors'),(f,k,v[k].get('issue'))
  row['Interleaved undo via '+k]=v[k]['pass']
 v=checked(f.with_suffix('.layout'))
 row['No DOM collisions or overflow']=all(not x['hits'] and not x['overflow'] for x in v.values())
 rows.append(row)
arms=['control','prior','nudge']
table=['| Test | Without | 2.17.34 | 2.17.38 |','|---|---:|---:|---:|']
for key in list(rows[0])[2:]:
 table.append('| '+key+' | '+' | '.join(str(sum(bool(r[key]) for r in rows if r['arm']==a))+'/'+str(sum(r['arm']==a for r in rows)) for a in arms)+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(rows)==12 and len(read(Path('sequence.json')))==352
for page in ['Review','Revision']:
 live=read(Path('live'+page+'.json'))
 assert len(live)==16 and all(x.get('typed') and not x.get('issue') and not x['overflow'] for x in live)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
Path('README.md').write_text('# Waxwing · Recovering alternate edits\n\n[Without vs revised](http://127.0.0.1:48731/185/Review) · [Earlier vs revised](http://127.0.0.1:48731/185/Revision)\n\n'+get(Path('protocol.md'))+'\n\n'+'\n'.join(table)+'\n\n'+get(Path('notes.md')),encoding='utf8')
with zipfile.ZipFile('Waxwing-185.zip','w',8) as z:
 for f in [*root.iterdir(),*out.glob('show*'),*Path('repeat').resolve().iterdir(),archive]:
  if f.is_file() and (f==archive or f.suffix not in ['.attempt','.zip','.log']):z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Waxwing-185.zip').testzip()
