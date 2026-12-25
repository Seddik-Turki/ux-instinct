from pathlib import Path
def sub(f,a,b):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 assert a in s,a
 p.write_text(s.replace(a,b),encoding='utf8')
for n in ['samples.py','check_sequence.py']:sub(n,"'interrupt','sequential']","'interrupt','sequential','chatundo']")
for n in ['check_sequence.py','report.py']:
 sub(n,'==960' if Path.cwd().name.endswith('139') else '==1920','==1024' if Path.cwd().name.endswith('139') else '==2048')
sub('report.py',"arms=['control'","tests['Chat after Send without simultaneous care editing']='chatundo.both'\narms=['control'")
sub('report.py',"'interruption','sequential'","'interruption','sequential','chatundo'")
sub('samples.py',' return dict(sequential=',""" ch=read(f.with_suffix('.chatundo'))
 assert not any(ch[k].get('issue') or ch[k].get('errors') for k in ['keys','browser'])
 chat=[[ch[k][step] or 'Empty' for k in ['keys','browser']] for step in ['new','undo','again','redo']]
 return dict(chatundo=chat,sequential=""")
sub('replay.html','</select>','<option value="chatundo">Chat after Send</option></select>')
for key,val in [('const actions=',"['New draft','Undo','Undo again','Redo']"),("$('story').textContent=","'Send Signal 419. Insert Iris 174 as one edit, undo twice and redo once. The new draft should return. Look for old text in the composer.'"),("$('metric1').textContent=","'Shortcut'"),("$('metric2').textContent=","'Browser'")]:
 sub('replay.js',key,key+"mode==='chatundo'?"+val+":")

