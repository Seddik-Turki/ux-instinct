from pathlib import Path
p=Path('report.py')
s=p.read_text()
s=s.replace('rows=[]',"""tests['Send reachable at all heights']=''
tests['Total clear at all heights']=''
tests['Combined with all heights']=''
arms=['control','prior','nudge']
rows=[]""")
s=s.replace('for k,m,a in plan:',"for k,m,a in [(k,m,a) for k in tasks for m in models for a in arms]:")
s=s.replace("meta['arm']==a and meta['hint']==('' if a=='control' else get(root/'revised.txt').strip())","meta['arm']==('nudge' if a=='prior' else a) and meta['hint']==('' if a=='control' else get((root.parent/'research-128' if a=='prior' else root)/'revised.txt').strip())")
s=s.replace(' rows.append(row)\nwith open',""" heights=read(f.with_suffix('.heights'))
 assert set(heights)=={'600','720','860'} and all('clicked' in v and 'clear' in v and not v.get('errors') for v in heights.values())
 row['Send reachable at all heights']=int(all(v['clicked'] for v in heights.values()))
 row['Total clear at all heights']=int(all(v['clear'] for v in heights.values()))
 row['Combined including pointer access']*=int(heights['860']['clicked'])
 row['Combined with all heights']=row['Combined including pointer access']*row['Send reachable at all heights']*row['Total clear at all heights']
 rows.append(row)
with open""")
s=s.replace("['control','nudge']","arms").replace('Without | With |','Without | 2.17.22 | 2.17.23 |').replace('|---|---:|---:|','|---|---:|---:|---:|')
s=s.replace('Rate design before opening','[Earlier versus revised](http://127.0.0.1:48731/132/Revision). Rate design before opening').replace('Browser undo or Quantity arrows','Browser undo, Quantity arrows or Short windows')
s=s.replace('The original prompt and both arms were frozen before generation.','All earlier builds are historical comparisons. The height check scrolls the quoted total into view and checks the frontmost element at three points on each visible text fragment. It then scrolls Send into view and sends a real mouse click to its center, checking receipt of a trusted click. It cannot measure contrast or guarantee whole glyph visibility.')
p.write_text(s)

