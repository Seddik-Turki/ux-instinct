from samples import *
import zipfile
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
tests={'Continue typing online':'online','Continue typing offline':'offline','Notes history, switching and reopen':'edit','Two tabs edit different fields':'cross','Post-send undo with keys':'keys','Post-send browser undo':'browser','Queue once with a newer draft':'queue','Close offline with repeated messages':'interrupt','Primary outcome':'online offline edit cross keys browser queue interrupt','Immediate typing':'rapid','Choose notes after sending':'choose','Same draft across tabs':'stale','Reorder and reopen with both edits':'rundown'}
rows=[]
for k,m,a in [(k,m,a) for k in tasks for m in models for a in ['control','nudge']]:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==('nudge' if a=='prior' else a) and meta['hint']==('' if a=='control' else get((root.parent/'research-167' if a=='prior' else root)/'revised.txt').strip())
 samples(f)
 row=dict(run=k[-1],model=m,arm=a,digest=meta['output'])
 def passed(key):
  x=read(f.with_suffix('.'+key))
  return bool(x[{'queue':'protected','cross':'both'}.get(key,'pass')])
 for label,keys in tests.items():row[label]=int(all(passed(key) for key in keys.split()))
 widths=[r for r in read(root/'narrow.json') if r['name']==f.stem]
 assert len(widths)==3
 row['Fits 320, 360 and 390']=int(all(r['extra']<=1 for r in widths))
 cycle=read(f.with_suffix('.cycle'))
 row['One undo clears entire typed draft and redo restores it']=int(cycle['once']['pass'])
 row['One undo then redo restores typed draft']=int(cycle['once']['values'][0]!='Iris 174' and cycle['once']['values'][-1]=='Iris 174')
 row['Undo to empty with variable steps']=int(read(f.with_suffix('.boundary'))['edge']['pass'])
 key=read(f.with_suffix('.keyboardMove'))
 row['Keyboard reorder, focus and reopen']=int(all(key.get(k) for k in ['reachable','moved','focus','persisted']))
 inter=read(f.with_suffix('.interleave'))
 row['Interleaved fields, shortcuts and browser']=int(all(inter[k]['pass'] for k in ['keys','browser']))
 fast=read(f.with_suffix('.fastclose'))
 row['Close on last key']=int(fast['0']['pass'])
 row['Close after one second']=int(fast['1000']['pass'])
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Test | Without | 2.17.34 |','|---|---:|---:|']
for label in list(tests)+['Fits 320, 360 and 390','One undo clears entire typed draft and redo restores it','One undo then redo restores typed draft','Undo to empty with variable steps','Keyboard reorder, focus and reopen','Interleaved fields, shortcuts and browser','Close on last key','Close after one second']:
 table.append('| '+label+' | '+' | '.join(str(sum(x[label] for x in rows if x['arm']==arm))+'/4' for arm in ['control','nudge'])+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(root/'sequence.json'))==960
for page in ('Review',):
 panels=read(root/('live'+page+'.json'))
 assert len(panels)==16 and all(not x.get('issue') for x in panels)
assert all(read(f.with_suffix('.previewSend'))['matches'] for f in out.glob('*.html'))
Path('README.md').write_text('# Waxwing · Release desk\n\n[Blind comparison](http://127.0.0.1:48731/173/Review)\n\n'+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Waxwing-173.zip','w',8) as z:
 for f in [*root.iterdir(),*out.glob('show*'),archive]:
  if not f.is_file() or f.name=='Waxwing-173.zip' or f.suffix in ['.attempt','.log']:continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Waxwing-173.zip').testzip()
