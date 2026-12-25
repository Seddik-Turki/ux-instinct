from common import *
for f in sorted(out.glob('*.html')):
 n=f.stem
 if sys.argv[1:] and n not in sys.argv[1:]:continue
 path=root/'survey'/(n+'.json')
 if not path.exists():
  print(n,'pending')
  continue
 d=read(path)['1280']
 print(n,d['errors'][:1],d['overflow'])
 for title,rows in d['frames']:
  print(' '.join(str(tag)+'#'+str(id or (cl if type(cl)==str else '') or '-')[:22]+'@'+str(tt or ph or al or txt or '-')[:18].strip() for tag,id,cl,tt,ph,al,txt in rows if tag!='svg' or id))
 print('hidden',' '.join(str(tag)+'#'+str(id or cl or '-')[:26]+'@'+str(label)[:20] for tag,id,cl,label,t,v in d['controls'] if not v and (tag!='BUTTON' or 'send' in str([id,cl,label]).lower())))
