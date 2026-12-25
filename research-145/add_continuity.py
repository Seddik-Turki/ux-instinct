from pathlib import Path
def sub(f,a,b):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 assert a in s,a
 p.write_text(s.replace(a,b),encoding='utf8')
for n in ['samples.py','check_sequence.py']:sub(n,"'chatundo','stale']","'chatundo','stale','continuity']")
for n in ['check_sequence.py','report.py']:sub(n,'==2176','==2304')
sub('report.py',"arms=['control'","tests['Type again after Send online and offline']='continuity.both'\narms=['control'")
sub('report.py',"'sequential','chatundo','stale'","'sequential','chatundo','stale','continuity'")
sub('samples.py',' return dict(stale=',""" cc=read(f.with_suffix('.continuity'))
 assert all(not cc[k].get('issue') and not cc[k].get('errors') for k in ['online','offline'])
 def follow(k):
  v=cc[k]
  return ['Ready' if v['focus'] else 'Elsewhere',v['afterKeys'] or 'Empty',v['final'] or 'Empty',str(v['count'])+' sent']
 return dict(continuity=list(map(list,zip(follow('online'),follow('offline')))),stale=""")
sub('replay.html','</select>','<option value="continuity">Keep typing after Send</option></select>')
for key,val in [('const actions=',"['Focus after click','Type Iris 174','After reconnect','Copies of first message']"),("$('story').textContent=","'Click Send on Signal 419. Wait 400 ms and type Iris 174 without clicking again. The first message should arrive once and the second should stay in the composer. The offline run reconnects after typing.'"),("$('metric1').textContent=","'Online'"),("$('metric2').textContent=","'Offline'")]:
 sub('replay.js',key,key+"mode==='continuity'?"+val+":")

