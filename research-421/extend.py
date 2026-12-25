from pathlib import Path
p=Path('gallery_build.py')
s=p.read_text(encoding='utf8').replace("def pair(f):","""sections.append(('Undo until empty',['First draft','Send','Type another draft','Undo until empty','One more Undo','Try to redo draft','Reopen']))
allm['exhaust']=allm['chat']
def pair(f):""").replace("   if m=='boundary':caption", """   if m=='exhaust' and k in ['undo','redo']:caption+=f" · {len(z[k+'Steps'])} presses"
   if m=='boundary':caption""")
p.write_text(s,encoding='utf8')
p=Path('audit.py')
s=p.read_text(encoding='utf8').replace('==20','==27').replace(" rows.append(row)",""" x=read(dest/(n+'.exhaust.json'))
 assert x['draft']['values'][2]=='Draft 67.' and x['undo']['values'][2]==''
 row['undoCount']=len(x['undoSteps'])
 row['staysEmpty']=not x['again']['values'][2]
 row['oldInRedo']=any('Send 54.' in v for v in x['redoSteps'])
 row['fullRecovery']=x['redo']['values'][2]==x['reopen']['values'][2]=='Draft 67.'
 row['oneCopy']=all(x[k]['sent']==1 for k in allm['exhaust'][1:])
 rows.append(row)""")
p.write_text(s,encoding='utf8')
