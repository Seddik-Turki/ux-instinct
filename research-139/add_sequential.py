from pathlib import Path
def sub(n,a,b):
 p=Path(n)
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
for n in ['samples.py','check_sequence.py']:sub(n,"'roundNative','interrupt']","'roundNative','interrupt','sequential']")
for n in ['check_sequence.py','report.py']:sub(n,'896','960')
sub('report.py',"arms=['control','nudge']","""tests['Sequential edit, save, quantity and reopen']='sequential.pass'
tests['Recovered care, draft, quantity and price']='sequential.reopen'
arms=['control','nudge']""")
sub('report.py',"'movement','interruption'","'movement','interruption','sequential'")
sub('samples.py',' return dict(interrupt=',""" s=read(f.with_suffix('.sequential'))
 assert not s.get('issue') and not s['errors']
 seq=[['Undo and redo',kept(s['undo'] and s['redo'])],['Save care',kept(s['saved'])],['Increase by one',kept(s['changed'])],['Reopen', 'All four' if s['reopen'] else 'Missing '+', '.join(k for k in ['draft','instructions','price','quantity'] if not s[k])]]
 return dict(sequential=seq,interrupt=""")
sub('replay.html','</select>','<option value="sequential">Edit and resume</option></select>')
for key,val in [('const actions=',"['Undo and redo','Save care','Increase by one','Reopen']"),("$('story').textContent=","'Leave a draft in chat. Edit care, undo and redo, then save. Increase quantity by one. Reopen and check the care instructions, draft, new quantity and updated price.'"),("$('metric1').textContent=","'Action'"),("$('metric2').textContent=","'Kept'")]:
 sub('replay.js',key,key+"mode==='sequential'?"+val+":")
sub('compare.py','Check the Japanese input and Undo after Send recordings.','Try Edit and resume or Close while offline. Simultaneous history tests are unavailable when care opens in a dialog.')
sub('report.py','Switch jobs','Switch batches')
sub('report.py','notes','care instructions')
sub('report.py',"root/'care instructions.md'","root/'notes.md'")

