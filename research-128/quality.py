from pathlib import Path
p=Path('report.py')
s=p.read_text().replace("rows=[]","tests['Combined including pointer access']=tests['Combined behavior']\nrows=[]",1)
s=s.replace("if label=='Combined behavior'","if label.startswith('Combined')")
s=s.replace(" rows.append(row)\nwith open", """ hit=read(f.with_suffix('.hitDraft'))['1280']
 assert 'center' in hit
 row['Combined including pointer access']*=int(hit['center'] and not read(f.with_suffix('.queue')).get('keyboardFallback'))
 rows.append(row)
with open""")
s=s.replace("root/'results.csv',","root/'results.csv',root/'startup.json',")
s=s.replace("print(*table,sep=", """table.insert(2,'| App started | '+' | '.join(str(sum(r['editor']!='startup failure' for r in rows if r['arm']==a))+'/4' for a in ['control','nudge'])+' |')
print(*table,sep=""")
p.write_text(s)
p=Path('compare.py')
s=p.read_text().replace('A startup error is a failed original build.', 'If a panel fails to load, the recorded tests show whether the original app started.')
p.write_text(s)
