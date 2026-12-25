from pathlib import Path
import shutil
prev=Path('../research-87')
for name in ['study.py','brief.txt','proposed.txt','host.py','common.py','narrow.py','mobile.py','scout.py','check.py','verify.py','candidate/route.py','candidate/library.json']:
 dest=Path(name)
 dest.parent.mkdir(exist_ok=True)
 shutil.copyfile(prev/name,dest)
p=Path('study.py')
s=p.read_text()
s=s[:s.index('plan=')]+"""plan=[(k,m,'revised') for k in tasks for m in models]
"""+s[s.index('def prompt'):]
s=s.replace("'brief.txt','host.py'","'brief.txt','host.py','candidate/route.py','candidate/library.json','proposed.txt'").replace("z.read('package/'+n)","(root/'candidate'/n).read_bytes()").replace("assert hint and 'python' not in hint","assert hint==get(root/'proposed.txt').strip()")
p.write_text(s)
Path('points.json').write_text('{}')
