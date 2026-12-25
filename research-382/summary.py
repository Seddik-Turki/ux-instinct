from pathlib import Path
import json,sys
for f in Path('outputs').glob('*.inventory'):
 if sys.argv[1:] and not any(k in f.stem for k in sys.argv[1:]):continue
 a=json.loads(f.read_text())
 print(f.stem,a['errors'][:2])
 for fr,items in a['frames']:
  print(fr[:70],end=' ')
  print(' | '.join((t[0:3]+('#'+i if i else '.'+c[:22])+' '+role+' '+name[:21]).strip() for t,i,c,role,name,w in items[:42] if t!='svg'))

