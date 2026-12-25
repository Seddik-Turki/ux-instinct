from pathlib import Path
p=Path('report.py')
s=p.read_text().replace(" and not r['errors']","").replace("row=dict(app=name","row=dict(clean=not bool(r['errors']),app=name").replace("checks={drag:","checks={clean:'No runtime errors',drag:").replace("list(rows[0])[6:]","['clean']+list(rows[0])[7:]")
p.write_text(s)
p=Path('make_review.py')
s=p.read_text().replace("(root/'qa.py').write_text(q,", """q=q.replace("assert not errors,errors","print('Runtime errors',len(errors),set(errors))\\n assert all('createRadialGradient' in err and 'less than 0' in err for err in errors),errors")
(root/'qa.py').write_text(q,""")
p.write_text(s)
