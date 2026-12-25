from pathlib import Path
exec(Path('add_cycle.py').read_text().split("change('replay.html'")[0])
change('replay.html','<option value="cycle">','<option value="edge">Undo to empty</option><option value="cycle">')
change('replay.js',' cycle:[',""" edge:['Send Violet, then type Terracotta. Undo until empty and try one extra Undo. Redo should restore the last unit removed, which may be one letter or a whole word.','Expected','Actual','Undo count','At empty','Extra Undo','Redo'],
 cycle:[""")
change('samples.py',' return dict(cycle=',""" edge=read(f.with_suffix('.boundary'))['edge']
 assert not edge.get('errors') and not edge.get('issue')
 track=[['Varies',str(edge['steps'])],['Empty',edge['values'][-3] or 'Empty'],['Empty',edge['values'][-2] or 'Empty'],[edge['expected'],edge['values'][-1] or 'Empty']]
 return dict(edge=track,cycle=""")
change('check_sequence.py',"'typing','cycle'", "'typing','edge','cycle'")
change('check_sequence.py',"mode=='cycle'","mode=='edge'")
change('check_sequence.py','==576','==640')
change('report.py','==576','==640')
change('report.py',' rows.append(row)',""" row['Undo to empty with variable steps']=int(read(f.with_suffix('.boundary'))['edge']['pass'])
 rows.append(row)""")
change('report.py',"'Typed keys singleWord']", "'Typed keys singleWord','Undo to empty with variable steps']")

