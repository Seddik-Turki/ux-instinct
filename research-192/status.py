from pathlib import Path
import json
for p in sorted(Path().glob('show*.one.chatkeys')):
 name=p.name.split('.')[0]
 print(name,end=' ')
 for rep in ['one','two']:
  for mode in ['chatkeys','essaykeys','chatbrowser','essaybrowser']:
   f=Path(name+'.'+rep+'.'+mode)
   if not f.exists():print('.',end=' ');continue
   r=json.loads(f.read_text())
   if r.get('issue') or r['errors']:print(str(r.get('issue') or r['errors'])[:68],end=' ');continue
   print('ok' if r['pass'] else ''.join(k[0] for k in ['history','focus','return','first','second','private'] if not r[k]),end=' ')
 print()
