from pathlib import Path
s=Path('../research-181/report.py').read_text(encoding='utf8')
s=s.replace('piano','capsule').replace('Piano','Capsule').replace('sofa','rover').replace(",'Move, undo, redo, cancel drag and reload':'persist.pass'",",'Orbit then Right and Left':'orbit.pass'").replace("'two','persist'","'two'").replace("'control','prior','nudge'","'control','nudge'").replace('2.17.35 | 2.17.37 |','2.17.48 |').replace('---:|---:|---:|','---:|---:|')
s=s[:s.index(' rows.append(row)')]+""" v=read(f.with_suffix('.views'))
 assert v['source']==meta['output'] and not v.get('issue') and not v['errors']
 for axis in ['horizontal','vertical']:
  for view in ['front','right','back','left']:
   row[view+' '+axis]=int(v[view][axis])
  row['All four '+axis]=int(all(row[x+' '+axis] for x in ['front','right','back','left']))
 sw=read(f.with_suffix('.sweep'))
 assert sw['source']==meta['output'] and not sw['errors']
 row['Fits sampled widths']=int(all(o<=1 for _,o in sw['rows']))
 row['No DOM collision flags']=int(not any(x['hits'] for x in read(f.with_suffix('.layout')).values()))
"""+s[s.index(' rows.append(row)'):]
s=s[:s.index('assert len(read(root')]+"""assert len(read(root/'sequence.json'))==640
panels=read(root/'liveReview.json')
assert len(panels)==16 and all(x['match'] for x in panels)
Path('README.md').write_text('# Orbit Hall · Camera-relative movement\\n\\n[Blind review](http://127.0.0.1:48731/218/Review)\\n\\n'+get(root/'protocol.md')+'\\n\\n'+'\\n'.join(table)+'\\n\\n'+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Orbit Hall-218.zip','w',8) as z:
 for f in [*root.iterdir(),*out.glob('show*'),archive,root/'fix/route.py',root/'fix/library.json']:
  if not f.is_file() or f.suffix in ['.attempt','.log','.initial','.zip'] and f!=archive or 'vote' in f.name.lower() or 'ballot' in f.name.lower() and f.suffix!='.py':continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Orbit Hall-218.zip').testzip()
"""
Path('report.py').write_text(s,encoding='utf8')
