from pathlib import Path
old=Path('../research-106')
for name in ['review.py','qa.py','ballot_test.py','results.py']:
 s=(old/name).read_text(encoding='utf8').replace('106','107').replace('recoverable','compact')
 if name=='review.py':
  s=s.replace("  folder=work.parent", "  folder=longform if f.stem.endswith('recoverable') else work.parent")
  s+="\nif __name__=='__main__':build('Original','recoverable')\n"
 if name=='qa.py':
  s=s.replace("else 'durable'","else 'recoverable' if page=='Original' else 'durable'")
 if name=='ballot_test.py':s=s.replace("['Review','Revision']","['Review','Revision','Original']")
 if name=='results.py':
  s=s.replace("['Review','Revision']","['Review','Revision','Original']").replace("'coverage.log',","'coverage.log','packaged.txt','frozen-unit.log',")
 Path(name).write_text(s,encoding='utf8')
for f in (old/'outputs').glob('*.history'):Path('outputs',f.name).write_bytes(f.read_bytes())
s=(old/'history.py').read_text(encoding='utf8')
s=s.replace("name.endswith('recoverable')","name.endswith('compact')")
i=s.index("     if 'editedFull'")
j=s.index("     if 'editedFull'",i+1)
s=s[:i]+s[j:]
Path('history.py').write_text(s,encoding='utf8')
Path('restore.py').write_bytes((old/'restore.py').read_bytes())
