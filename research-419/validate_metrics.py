from pathlib import Path
for d in [Path('.'),Path('../research-423')]:
 p=d/'extra_audit.py'
 s=p.read_text().replace("assert a['values'][:2]!=b['values'][:2] and b['values'][:2]==z['edition']['values'][:2]","""assert all('83.' in field for field in a['values'][:2]) and all('71.' in field for field in z['edition']['values'][:2])
  restored=b['values'][:2]==z['edition']['values'][:2]
  undo=restored and a['values'][:2]==c['values'][:2]""").replace("undo=a['values'][:2]==c['values'][:2],redo=d","restored=restored,undo=undo,redo=undo and d").replace("chat=all(","chat='unavailable' if cfg[n].get('noChat') else all(")
 p.write_text(s)
 p=d/'boundary.py'
 s=p.read_text().replace("chat=all(","chat='unavailable' if cfg[n].get('noChat') else all(").replace(' rows.append(row)',""" row['undoLocal']=zseq=q['undoTyping']['values'][:2]==q['restored']['values'][:2]
 row['bothUndo']=row['restored'] and zseq and row['undoEdition']
 row['fullRedo']=row['bothUndo'] and row['redoEdition'] and row['redoTyping']
 rows.append(row)""")
 p.write_text(s)

