from pathlib import Path as P
p=P('integrate.py')
s=p.read_text(encoding='utf-8-sig').replace("D[k]['text']+=' '+t","D[k]['extra']=t")
s+= """
route=read('package/route.py').replace(' return ids,body', ''' # Keep optional details from crowding out other primary actions.
 for key in ids:
  note=indexed[key].get('extra','')
  if note and len(body)+len(note)+1<=LIMIT:body+=chr(10)+note
 return ids,body''')
for folder in ['package','ux-instinct/scripts']:put(folder+'/route.py',route)
"""
p.write_text(s,encoding='utf8')
