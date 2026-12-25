from pathlib import Path
def change(name,a,b):
 p=Path(name)
 s=p.read_text(encoding='utf8')
 assert s.count(a)==1,a
 p.write_text(s.replace(a,b),encoding='utf8')
change('replay.html','<option value="history">','<option value="cycle">One Undo vs two</option><option value="history">')
change('replay.js',' history:[',""" cycle:['Type Signal 419 and send it. Type Iris 174 one key at a time. Undo once or twice, then redo. Look at what returns to the composer.','One Undo','Two Undos','New draft','First Undo','Second Undo','Redo'],
 history:[""")
change('samples.py',' return dict(typing=',""" typed=read(f.with_suffix('.cycle'))
 assert all(not t.get('errors') and not t.get('issue') for t in typed.values())
 once=typed['once']['values']
 twice=typed['twice']['values']
 cycle=[['Iris 174','Iris 174'],[once[0] or 'Empty',twice[0] or 'Empty'],['Skipped',twice[1] or 'Empty'],[once[1] or 'Empty',twice[2] or 'Empty']]
 return dict(cycle=cycle,typing=""")
change('check_sequence.py',"'typing','history'","'typing','cycle','history'")
change('check_sequence.py',"mode=='ime'","mode=='cycle'")
change('check_sequence.py','==512','==576')
change('report.py','==512','==576')
change('report.py',' rows.append(row)',""" for k in ['once','twice','singleWord']:
  row['Typed keys '+k]=int(read(f.with_suffix('.cycle'))[k]['pass'])
 rows.append(row)""")
change('report.py',"+['Fits 320, 360 and 390']", "+['Fits 320, 360 and 390','Typed keys once','Typed keys twice','Typed keys singleWord']")

