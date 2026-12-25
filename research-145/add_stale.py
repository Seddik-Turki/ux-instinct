from pathlib import Path
def sub(f,a,b):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 assert a in s,a
 p.write_text(s.replace(a,b),encoding='utf8')
for n in ['samples.py','check_sequence.py']:sub(n,"'sequential','chatundo']","'sequential','chatundo','stale']")
for n in ['check_sequence.py','report.py']:sub(n,'==2048','==2176')
sub('report.py',"arms=['control'","tests['Later draft survives older tab switching batches']='stale.pass'\narms=['control'")
sub('report.py',"'interruption','sequential','chatundo'","'interruption','sequential','chatundo','stale'")
sub('samples.py',' return dict(chatundo=',""" st=read(f.with_suffix('.stale'))
 assert not st.get('issue') and not st['errors']
 stale=[['Cuttings 305',st['inherited']],[st['first'],st['second']],[st['oldTab'],'Closed'],[st['elsewhere'] or 'Empty',st['final'] or 'Empty']]
 return dict(stale=stale,chatundo=""")
sub('replay.html','</select>','<option value="stale">Same draft in two tabs</option></select>')
for key,val in [('const actions=',"['Open second tab','Edit second draft','Close second tab','Switch first and reopen']"),("$('story').textContent=","'Start Cuttings 305 in Basil. Open another tab and replace the draft with Seedlings 743. Close the second tab. Switch the first to Fern and close it. The last row shows Fern before closing and Basil after reopening.'"),("$('metric1').textContent=","step===3?'Fern':'First tab'"),("$('metric2').textContent=","step===3?'Basil':'Second tab'")]:
 sub('replay.js',key,key+"mode==='stale'?("+val+"):")

