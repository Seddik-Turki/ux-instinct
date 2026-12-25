from pathlib import Path
p=Path('report.py')
s=p.read_text()
a=s.index(" for k in ['once'")
b=s.index(" row['Undo to",a)
s=s[:a]+""" cycle=read(f.with_suffix('.cycle'))
 row['One undo clears entire typed draft and redo restores it']=int(cycle['once']['pass'])
 row['One undo then redo restores typed draft']=int(cycle['once']['values'][0]!='Iris 174' and cycle['once']['values'][-1]=='Iris 174')
"""+s[b:]
s=s.replace("'Typed keys once','Typed keys twice','Typed keys singleWord'","'One undo clears entire typed draft and redo restores it','One undo then redo restores typed draft'")
p.write_text(s)

